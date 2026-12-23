# -*- coding: utf-8 -*-
"""Validation for the 2026-12-23 deliverable pair (after board expansion + subscription basis)."""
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
check("composite count is 65", n_comp == 65, str(n_comp))
live_only = md.split("## 方法论与局限")[0]
check("no NaN / None in the live segment", "NaN" not in live_only and "None" not in live_only)
rank_block = md[md.find("# 大模型权威总表"):md.find("## 分项能力")]
widths = {len(l.split("|")) for l in rank_block.split("\n") if l.startswith("|")}
check("ranking table rows all have the same column count", len(widths) == 1, str(sorted(widths)))
odd = [i for i, l in enumerate(md.split("\n"), 1) if l.count("**") % 2]
check("bold markers balanced on every line", not odd, str(odd[:5]))

# 2. new models
for mid, vendor, lic, ow in (
        ("claude-opus-5-6", "anthropic", "Proprietary", 0),
        ("claude-sonnet-5-6", "anthropic", "Proprietary", 0),
        ("gpt-6.2-cyber", "openai", "Proprietary", 0),
        ("gpt-ada", "openai", "Proprietary", 0),
        ("kimi-k3.2-flash", "moonshot", None, 0)):
    row = cur.execute("SELECT vendor_id, open_weights, license, is_latest FROM models WHERE id=?", (mid,)).fetchone()
    check("%s in pool (%s)" % (mid, vendor), row is not None and row[0] == vendor, str(tuple(row) if row else None))
    check("%s open_weights=%d lic=%s" % (mid, ow, lic), row is not None and row[1] == ow and row[2] == lic)

check("all five new models scored", {"claude-opus-5-6", "claude-sonnet-5-6", "gpt-6.2-cyber", "gpt-ada", "kimi-k3.2-flash"} <= scored)
check("glm-5.4 promoted to ranking (6 boards)", "glm-5.4" in scored)
check("hy4 promoted to ranking (7 boards)", "hy4" in scored)
unrated = {r[0] for r in cur.execute("SELECT id FROM models WHERE id NOT IN (SELECT model_id FROM composite_scores)")}
check("only hy4-lite left unrated", unrated == {"hy4-lite"}, str(sorted(unrated)))
check("hy4-lite in unrated section", "Hy4 preview 轻量版" in md.split("## 待评级")[1].split("## 选型结论")[0])

# 3. boards expansion
for lb, metric, ov, n in (
        ("AA-v5.1-Intelligence", "intelligence_index", 1, 28),
        ("AA-v2.1-CodingAgent", "coding_agent_index", 0, 31),
        ("TerminalBench-4.1", "tb41_pct", 0, 42),
        ("AA-TerminalBench-4.1", "aa_tb41_pct", 0, 32),
        ("Arena-Code-WebDev", "arena_score", 0, 54),
        ("Arena-Agent-Overall", "net_improvement_pct", 0, 48),
        ("OpenDesign-Arena", "quality_score", 0, 22),
        ("Vals-VibeCode-1.1.1", "vibe_code_pct", 0, 44),
        ("Vals-ProgramBench", "raw_pass_pct", 0, 32)):
    row = cur.execute("SELECT COUNT(*), MIN(is_overall), MAX(is_overall) FROM benchmarks WHERE leaderboard=? AND metric=?", (lb, metric)).fetchone()
    check("board %s rows=%d ov=%d" % (lb, n, ov), row[0] == n and row[1] == ov and row[2] == ov, str(tuple(row)))
old = cur.execute("SELECT COUNT(*) FROM benchmarks WHERE leaderboard IN ('AA','AA-Coding-Index')").fetchone()[0]
check("old AA v4.2 / AA-Coding-Index removed", old == 0, str(old))

# 4. subscription basis
sub = json.load(open(os.path.join(HERE, "subscription_quota.json"), encoding="utf-8"))
check("subscription_quota.json has points", len(sub["points"]) >= 40, str(len(sub["points"])))
check("entry plans cover >= 20 models", len(sub["entry_plan"]) >= 20, str(len(sub["entry_plan"])))
three = {r[0] for r in cur.execute("SELECT id FROM models WHERE vendor_id IN ('anthropic','openai','google')")}
pe_models = {r[0] for r in cur.execute("SELECT DISTINCT model_id FROM prices WHERE scenario='plan_equiv'")}
check("plan_equiv covers all three-vendor priced models", (three - {"gpt-ada", "gpt-6.2-cyber"}) <= pe_models, str(sorted((three - {"gpt-ada", "gpt-6.2-cyber"}) - pe_models)))
bad = []
for row in cur.execute("SELECT model_id, output_per_m FROM prices WHERE scenario='plan_equiv'"):
    api = cur.execute("SELECT output_per_m FROM prices WHERE model_id=? AND scenario='standard' AND currency='USD'", (row[0],)).fetchone()
    if not api or row[1] is None or row[1] >= api[0] * 7.1:
        bad.append(row[0])
check("every plan_equiv output < its USD API list price * 7.1", not bad, str(bad[:5]))
r = cur.execute("SELECT output_per_m FROM prices WHERE model_id='claude-opus-5-6' AND scenario='plan_equiv'").fetchone()
check("opus 5.6 plan_equiv out = 2.225 (d=1.567%)", r and abs(r[0] - 2.2251) < 0.02, str(r[0] if r else None))
check("plans table has 15 rows", cur.execute("SELECT COUNT(*) FROM plans").fetchone()[0] == 15)
check("OpenAI/Google plans in plans table",
      cur.execute("SELECT COUNT(*) FROM plans WHERE id LIKE 'openai-%' OR id LIKE 'google-%'").fetchone()[0] == 6)

_tc = json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))["models"]
check("27 models carry sub cost", sum(1 for v in _tc.values() if v.get("sub_cny")) == 27, str(sum(1 for v in _tc.values() if v.get("sub_cny"))))
check("opus 5.6 sub task cost (0.181)", abs(_tc["claude-opus-5-6"]["sub_cny"] - 0.181) < 0.005, str(_tc["claude-opus-5-6"].get("sub_cny")))
check("gpt-6.3-astra sub task cost (0.300)", abs(_tc["gpt-6.3-astra"]["sub_cny"] - 0.300) < 0.005, str(_tc["gpt-6.3-astra"].get("sub_cny")))
check("gpt-6.2-cyber has no sub cost", "sub_cny" not in _tc.get("gpt-6.2-cyber", {}))
check("gpt-ada absent from task_cost", "gpt-ada" not in _tc)

# 5. prose / dates
check("live segment carries the 12-23 stamp", "更新时点：**2026-12-23**" in md)
check("no stale output path pointer", "master_table_20261220" not in md)
_title = live_only.split("| 排名 |")[0]
check("title/subtitle carry no regional partition",
      ("全球模型统一排名" in _title) and not any(k in _title for k in ("国产大模型", "国产阵营", "境外厂商")))
check("12/23 read-the-table note present", "读表提醒（12/23）" in live_only)
check("12/23 change-log entry present (exactly once)", md.count("12/23 变更") == 1, str(md.count("12/23 变更")))
check("subscription section present", "## 订阅套餐与订阅 token 额度" in md)
check("price column shows subscription monthly fee for 三 vendors", "¥142/月" in md and "¥710/月" in md)
check("archived vals.ai note recorded", "已归档" in md)
check("no 12/20 board claims left in POS", "12/20 板" not in md.split("## 选型结论")[0].split("| 排名 |")[1])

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
check("scatter mentions subscription basis in note", "订阅" in html)
check("default view = representative models", ("代表性模型" in html) and ("btn-rep" in html))
check("new anthropic reps present", ("claude-opus-5-6" in html) and ("claude-sonnet-5-6" in html))

# 7. effort ladders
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

# 8. pool size
check("models is 66", cur.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 66)
check("benchmarks is 691", cur.execute("SELECT COUNT(*) FROM benchmarks").fetchone()[0] == 691)
check("prices is 145", cur.execute("SELECT COUNT(*) FROM prices").fetchone()[0] == 145)
check("sources is 429", cur.execute("SELECT COUNT(*) FROM sources").fetchone()[0] == 429)
check("signals is 558", cur.execute("SELECT COUNT(*) FROM community_signals").fetchone()[0] == 558)
check("top score is Fable 5.2 = 65.1", abs(comp[0][1] - 65.1) < 0.05, "%.1f" % comp[0][1])
check("GPT-6.3 Astra is rank 2", comp[1][0] == "gpt-6.3-astra", comp[1][0])
check("Claude Opus 5.6 is rank 3", comp[2][0] == "claude-opus-5-6", comp[2][0])

print("\n%d checks, %d failed" % (nchecks[0], len(fails)))
if fails:
    print("FAILED:", fails)
sys.exit(1 if fails else 0)
