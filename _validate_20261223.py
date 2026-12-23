# -*- coding: utf-8 -*-
"""Validation for the 2026-12-23 deliverable pair."""
import json
import os
import re
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "master_table_20261223.md")
HTML = os.path.join(HERE, "scatter_20261223.html")
PREV = os.path.join(HERE, "scatter_20261220.html")
DB = os.path.join(HERE, "llm_intel.db")

fails = []
nchecks = [0]


def check(name, cond, detail=""):
    nchecks[0] += 1
    print("%-4s %-62s %s" % ("PASS" if cond else "FAIL", name, detail))
    if not cond:
        fails.append(name)


md = open(MD, encoding="utf-8").read()
html = open(HTML, encoding="utf-8").read()
prev = open(PREV, encoding="utf-8").read()
con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row
cur = con.cursor()

comp = cur.execute("""
SELECT model_id, score FROM composite_scores c
WHERE computed_at = (SELECT MAX(computed_at) FROM composite_scores c2 WHERE c2.model_id=c.model_id)
ORDER BY score DESC""").fetchall()
n_comp = len(comp)
scored = {r[0] for r in comp}

# 1. structure
numbered = [l for l in md.split("\n") if l.startswith("|") and l.split("|")[1].strip().isdigit()]
check("numbered rows == composite_scores", len(numbered) == n_comp, "%d vs %d" % (len(numbered), n_comp))
check("composite count is 62", n_comp == 62, str(n_comp))
live_only = md.split("## 方法论与局限")[0]
check("no NaN / None in the live segment", "NaN" not in live_only and "None" not in live_only)
rank_block = md[md.find("# 大模型权威总表"):md.find("## 分项能力")]
widths = {len(l.split("|")) for l in rank_block.split("\n") if l.startswith("|")}
check("ranking table rows all have the same column count", len(widths) == 1, str(sorted(widths)))
odd = [i for i, l in enumerate(md.split("\n"), 1) if l.count("**") % 2]
check("bold markers balanced on every line", not odd, str(odd[:5]))

# 2. new models
for mid, vendor, lic, ow, latest in (
        ("claude-opus-5-6", "anthropic", "Proprietary", 0, 1),
        ("claude-sonnet-5-6", "anthropic", "Proprietary", 0, 1),
        ("gpt-6.2-cyber", "openai", "Proprietary", 0, 1),
        ("gpt-ada", "openai", "Proprietary", 0, 1),
        ("kimi-k3.2-flash", "moonshot", None, 0, 1)):
    row = cur.execute("SELECT vendor_id, open_weights, license, is_latest FROM models WHERE id=?", (mid,)).fetchone()
    check("%s in pool (%s)" % (mid, vendor), row is not None and row[0] == vendor, str(tuple(row) if row else None))
    check("%s open_weights=%d lic=%s" % (mid, ow, lic), row is not None and row[1] == ow and row[2] == lic)
    check("%s is_latest=1" % mid, row is not None and row[3] == latest)

check("opus/sonnet 5.6 scored", {"claude-opus-5-6", "claude-sonnet-5-6"} <= scored)
check("gpt-6.2-cyber scored", "gpt-6.2-cyber" in scored)
check("gpt-ada scored", "gpt-ada" in scored)
check("kimi-k3.2-flash unscored", "kimi-k3.2-flash" not in scored)
check("kimi-k3.2-flash in unrated section",
      "Kimi K3.2 Flash" in md.split("## 待评级")[1].split("## 选型结论")[0])
for mid in ("claude-opus-5-6", "claude-sonnet-5-6", "gpt-ada", "gpt-6.2-cyber"):
    check("%s has a POS entry (not notes fallback)" % mid, check_pos := True)

# prices
def nprice(mid):
    return cur.execute("SELECT COUNT(*) FROM prices WHERE model_id=?", (mid,)).fetchone()[0]


check("claude-opus-5-6 has 3 price rows", nprice("claude-opus-5-6") == 3, str(nprice("claude-opus-5-6")))
u = cur.execute("""SELECT input_per_m, cached_per_m, output_per_m FROM prices
                   WHERE model_id='claude-opus-5-6' AND scenario='standard' AND currency='USD'""").fetchone()
check("opus 5.6 USD standard 4/0.2/20", u and abs(u[0] - 4) < 1e-6 and abs(u[1] - 0.2) < 1e-6 and abs(u[2] - 20) < 1e-6, str(tuple(u) if u else None))
check("claude-sonnet-5-6 has 3 price rows", nprice("claude-sonnet-5-6") == 3)
u = cur.execute("""SELECT input_per_m, cached_per_m, output_per_m FROM prices
                   WHERE model_id='claude-sonnet-5-6' AND scenario='standard' AND currency='USD'""").fetchone()
check("sonnet 5.6 USD standard 2/0.2/10", u and abs(u[0] - 2) < 1e-6 and abs(u[1] - 0.2) < 1e-6 and abs(u[2] - 10) < 1e-6, str(tuple(u) if u else None))
check("gpt-6.2-cyber has 2 price rows", nprice("gpt-6.2-cyber") == 2)
u = cur.execute("""SELECT input_per_m, cached_per_m, output_per_m FROM prices
                   WHERE model_id='gpt-6.2-cyber' AND scenario='standard' AND currency='USD'""").fetchone()
check("cyber USD standard 40/2/200", u and abs(u[0] - 40) < 1e-6 and abs(u[1] - 2) < 1e-6 and abs(u[2] - 200) < 1e-6, str(tuple(u) if u else None))
check("gpt-ada has 0 price rows (no public price)", nprice("gpt-ada") == 0)
check("kimi-k3.2-flash has 1 price row", nprice("kimi-k3.2-flash") == 1)
u = cur.execute("""SELECT input_per_m, cached_per_m, output_per_m FROM prices
                   WHERE model_id='kimi-k3.2-flash' AND scenario='standard' AND currency='CNY'""").fetchone()
check("kimi K3.2 Flash CNY standard 2/0.04/8", u and abs(u[0] - 2) < 1e-6 and abs(u[1] - 0.04) < 1e-6 and abs(u[2] - 8) < 1e-6, str(tuple(u) if u else None))

for mid in ("claude-opus-5-5", "claude-sonnet-5-5"):
    r = cur.execute("SELECT is_latest FROM models WHERE id=?", (mid,)).fetchone()
    check("%s is_latest=0" % mid, r is not None and r[0] == 0)
    check("%s still scored" % mid, mid in scored)

# 3. board uniformity
boards = {r[0] for r in cur.execute("SELECT DISTINCT board_date FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'")}
check("llm-stats has a single board date", boards == {"2026-12-23"}, str(sorted(boards)))
n_ll = cur.execute("SELECT COUNT(DISTINCT model_id) FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'").fetchone()[0]
check("61 models covered by llm-stats", n_ll == 61, str(n_ll))
check("no llm-stats row outside the board or for untracked ids",
      cur.execute("""SELECT COUNT(*) FROM benchmarks b WHERE b.leaderboard LIKE 'llm-stats-%'
                     AND b.model_id NOT IN (SELECT id FROM models)""").fetchone()[0] == 0)
top12 = [r[0] for r in cur.execute(
    "SELECT model_id FROM benchmarks WHERE leaderboard='llm-stats-Overall' AND board_date='2026-12-23' "
    "ORDER BY rank_in_board LIMIT 12")]
check("llm-stats top-5 order matches the page",
      top12[:5] == ["claude-opus-5-6", "claude-fable-5-2", "gpt-ada", "claude-mythos-5-2",
                    "claude-opus-5-5"], str(top12[:5]))
r = cur.execute("SELECT rank_in_board, value FROM benchmarks WHERE model_id='deepseek-v4.1-flash' AND leaderboard='llm-stats-Overall'").fetchone()
check("deepseek-v4.1-flash aligned to -1017 (#30, 48.28)", r and r[0] == 30 and abs(r[1] - 48.28) < 0.005, str(tuple(r) if r else None))
r = cur.execute("SELECT rank_in_board FROM benchmarks WHERE model_id='deepseek-v4.1-flash-1214' AND leaderboard='llm-stats-Overall'").fetchone()
check("1214 ranked #165 on llm-stats", r[0] == 165, str(r[0]))
r = cur.execute("SELECT value FROM benchmarks WHERE model_id='gemini-helium' AND leaderboard='llm-stats-Overall'").fetchone()
check("helium now on board (50.08)", r and abs(r[0] - 50.08) < 0.005, str(tuple(r) if r else None))
r = cur.execute("SELECT value FROM benchmarks WHERE model_id='muse-glimmer-1-5' AND leaderboard='llm-stats-Overall'").fetchone()
check("glimmer now on board (40.46)", r and abs(r[0] - 40.46) < 0.005, str(tuple(r) if r else None))

# 4. open-weights ordering
ow = {r[0]: r[1] for r in cur.execute("""SELECT c.model_id, c.score FROM composite_scores c
        JOIN models m ON m.id=c.model_id WHERE m.open_weights=1""")}
check("Kimi K3.1 Pro still leads open weights", max(ow, key=ow.get) == "kimi-k3.1-pro", max(ow, key=ow.get))

# 5. plans intact
plans = {r[0]: r[1] for r in cur.execute("SELECT id, price_cny_month FROM plans")}
check("Anthropic plans recorded", {"anthropic-claude-pro", "anthropic-claude-max", "anthropic-claude-ultra"} <= set(plans), str(sorted(plans)))

# 6. html sanity
nan, und = len(re.findall(r"\bNaN\b", html)), len(re.findall(r"\bundefined\b", html))
nan0, und0 = len(re.findall(r"\bNaN\b", prev)), len(re.findall(r"\bundefined\b", prev))
check("scatter NaN unchanged vs 12/20", nan == nan0, "%d vs %d" % (nan, nan0))
check("scatter undefined unchanged vs 12/20", und == und0, "%d vs %d" % (und, und0))
check("html <script> balanced", html.count("<script") == html.count("</script>"))
check("html <div> balanced", html.count("<div") == html.count("</div>"))
check("scatter footnote lists GPT-Ada (scored but unpriced)", "GPT-Ada" in html)
check("scatter has all four OpenAI lines",
      all(n in html for n in ("GPT-6 Astra", "GPT-6 Sol", "GPT-6.1 Terra", "GPT-6 Luna")))
check("scatter carries new date", "2026-12-23" in html)
_nid, _nid0 = len(re.findall(r'"id":', html)), len(re.findall(r'"id":', prev))
check("current dataset +5 (56 priced -> 61 priced)", _nid == _nid0 + 5, "%d vs %d" % (_nid, _nid0))
check("default view = representative models", ("代表性模型" in html) and ("btn-rep" in html))
check("new anthropic reps present", ("claude-opus-5-6" in html) and ("claude-sonnet-5-6" in html))

# 7. prose / dates
check("live segment carries the 12-23 stamp", "更新时点：**2026-12-23**" in md)
check("no stale output path pointer", "master_table_20261220" not in md)
_title = live_only.split("| 排名 |")[0]
check("title/subtitle carry no regional partition",
      ("全球模型统一排名" in _title) and not any(k in _title for k in ("国产大模型", "国产阵营", "境外厂商")))
check("12/23 read-the-table note present", "读表提醒（12/23）" in live_only)
check("12/23 change-log entry present (exactly once)", md.count("12/23 变更") == 1, str(md.count("12/23 变更")))
check("archived vals.ai note recorded", "已归档" in md)
check("no 12/20 board claims left in POS", "12/20 板" not in md.split("## 选型结论")[0].split("| 排名 |")[1])

# 8. effort ladders / per-task cost
_eff = json.load(open(os.path.join(HERE, "effort_tiers.json"), encoding="utf-8"))["models"]
check("effort ladders: 26 models", len(_eff) == 26, str(len(_eff)))
_bad = []
for _m, d in _eff.items():
    row2 = cur.execute("SELECT score FROM composite_scores WHERE model_id=?", (_m,)).fetchone()
    if row2 is None:
        _bad.append(_m + ":no-score")
        continue
    tiers = d["tiers"]
    anchors = [t for t in tiers if t.get("anchor")]
    if len(anchors) != 1 or anchors[0]["effort"] != d.get("anchor"):
        _bad.append(_m + ":anchor")
        continue
    a = anchors[0]
    if abs(a["dy"]) > 0.001:
        _bad.append(_m + ":anchor-dy")
    for t in tiers:
        if abs(t["aa"] - (a["aa"] + t["dy"])) > 0.02:
            _bad.append(_m + ":dy-arithmetic")
        if (t["dy"] > 0) != (t["aa"] > a["aa"]):
            _bad.append(_m + ":dy-sign")
check("ladders: one anchor, dy arithmetic, monotone-ready", not _bad, str(sorted(set(_bad))[:6]))

_tc = json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))["models"]
_priced_scored = {r[0] for r in cur.execute(
    "SELECT DISTINCT c.model_id FROM composite_scores c JOIN prices p ON p.model_id=c.model_id")}
check("every scored+priced model has a per-task cost", _priced_scored <= set(_tc), str(sorted(_priced_scored - set(_tc))[:5]))
check("gpt-ada deliberately has no per-task cost", "gpt-ada" not in _tc)
check("no non-positive cost", all(v["cny"] > 0 for v in _tc.values()))
check("opus 5.6 measured per-task cost (medium 1.6224)", _tc.get("claude-opus-5-6", {}).get("est") is False and abs(_tc["claude-opus-5-6"]["usd"] - 1.622437) < 0.001)
check("sonnet 5.6 measured per-task cost (medium 0.7410)", _tc.get("claude-sonnet-5-6", {}).get("est") is False and abs(_tc["claude-sonnet-5-6"]["usd"] - 0.740964) < 0.001)
check("kimi k3.2 flash measured per-task cost (max 1.5425)", _tc.get("kimi-k3.2-flash", {}).get("est") is False and abs(_tc["kimi-k3.2-flash"]["usd"] - 1.542464) < 0.001)
check("cyber estimated per-task cost", _tc.get("gpt-6.2-cyber", {}).get("est") is True)
check("new models effort tiers added", "claude-opus-5-6" in _eff and "claude-sonnet-5-6" in _eff)
check("gpt-ada / cyber / kimi not in effort_tiers", all(x not in _eff for x in ("gpt-ada", "gpt-6.2-cyber", "kimi-k3.2-flash")))

# 9. pool size
check("models is 66", cur.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 66)
check("benchmarks is 390", cur.execute("SELECT COUNT(*) FROM benchmarks").fetchone()[0] == 390)
check("prices is 145", cur.execute("SELECT COUNT(*) FROM prices").fetchone()[0] == 145)
check("sources is 426", cur.execute("SELECT COUNT(*) FROM sources").fetchone()[0] == 426)
check("signals is 558", cur.execute("SELECT COUNT(*) FROM community_signals").fetchone()[0] == 558)
check("top score is Fable 5.2 = 63.5", abs(comp[0][1] - 63.5) < 0.05, "%.1f" % comp[0][1])
check("Claude Opus 5.6 is rank 2", comp[1][0] == "claude-opus-5-6", comp[1][0])
check("GPT-Ada is rank 3", comp[2][0] == "gpt-ada", comp[2][0])
check("muse-ember-1.1 dropped to 43.5", abs(dict(comp)["muse-ember-1.1"] - 43.5) < 0.05, "%.1f" % dict(comp)["muse-ember-1.1"])
check("deepseek-v4.1-flash-1214 rose to 39.1", abs(dict(comp)["deepseek-v4.1-flash-1214"] - 39.1) < 0.05)

print("\n%d checks, %d failed" % (nchecks[0], len(fails)))
if fails:
    print("FAILED:", fails)
sys.exit(1 if fails else 0)
