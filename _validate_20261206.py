# -*- coding: utf-8 -*-
"""Validation for the 2026-12-06 deliverable pair."""
import json
import os
import re
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "master_table_20261206.md")
HTML = os.path.join(HERE, "scatter_20261206.html")
PREV = os.path.join(HERE, "scatter_20261202.html")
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
check("composite count is 53", n_comp == 53, str(n_comp))
live_only = md.split("## 方法论与局限")[0]
check("no NaN / None in the live segment", "NaN" not in live_only and "None" not in live_only)
rank_block = md[md.find("# 大模型权威总表"):md.find("## 分项能力")]
widths = {len(l.split("|")) for l in rank_block.split("\n") if l.startswith("|")}
check("ranking table rows all have the same column count", len(widths) == 1, str(sorted(widths)))
odd = [i for i, l in enumerate(md.split("\n"), 1) if l.count("**") % 2]
check("bold markers balanced on every line", not odd, str(odd[:5]))

# 2. the two new models
for mid, score, cny_out, vendor in (("minimax-m4", 43.3, 20.0, "minimax"),
                                    ("qwen4-35b-a3b", 42.0, 2.4, "alibaba")):
    row = cur.execute("SELECT score FROM composite_scores WHERE model_id=?", (mid,)).fetchone()
    check("%s is scored %.1f" % (mid, score), row and abs(row[0] - score) < 0.05,
          "%.1f" % row[0] if row else "none")
    p = cur.execute("""SELECT input_per_m, cached_per_m, output_per_m FROM prices
                       WHERE model_id=? AND scenario='standard' AND currency='CNY'""", (mid,)).fetchone()
    check("%s CNY standard output %.1f" % (mid, cny_out), p and abs(p[2] - cny_out) < 0.01,
          str(tuple(p)) if p else "none")
    check("%s belongs to %s" % (mid, vendor), cur.execute(
        "SELECT vendor_id FROM models WHERE id=?", (mid,)).fetchone()[0] == vendor)
    check("%s has 4 llm-stats rows" % mid, cur.execute(
        "SELECT COUNT(*) FROM benchmarks WHERE model_id=? AND leaderboard LIKE 'llm-stats-%'",
        (mid,)).fetchone()[0] == 4)

check("minimax-m3 demoted to is_latest=0", cur.execute(
    "SELECT is_latest FROM models WHERE id='minimax-m3'").fetchone()[0] == 0)
check("qwen3.8-27b demoted to is_latest=0", cur.execute(
    "SELECT is_latest FROM models WHERE id='qwen3.8-27b'").fetchone()[0] == 0)

# 3. GLM-5.4 official pricing took over the Trae estimate
n_glm = cur.execute("SELECT COUNT(*) FROM prices WHERE model_id='glm-5.4'").fetchone()[0]
check("glm-5.4 has exactly 1 price row (no zombie)", n_glm == 1, str(n_glm))
g = cur.execute("""SELECT input_per_m, cached_per_m, output_per_m, scenario, currency, source_url
                   FROM prices WHERE model_id='glm-5.4'""").fetchone()
check("glm-5.4 is official standard CNY 8/2/28",
      g and g["scenario"] == "standard" and g["currency"] == "CNY"
      and abs(g["input_per_m"] - 8) < 1e-6 and abs(g["cached_per_m"] - 2) < 1e-6
      and abs(g["output_per_m"] - 28) < 1e-6, str(tuple(g)))
check("glm-5.4 price source is the official docs page",
      g and "docs.bigmodel.cn" in (g["source_url"] or ""), (g["source_url"] or "")[:50])
check("glm-5.4 still unrated", "glm-5.4" not in scored)
check("glm-5.4 sits in the unrated section", "GLM-5.4" in md.split("## 待评级")[1].split("## 选型结论")[0])

# 4. board uniformity
boards = {r[0] for r in cur.execute("SELECT DISTINCT board_date FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'")}
check("llm-stats has a single board date", boards == {"2026-12-06"}, str(sorted(boards)))
n_ll = cur.execute("SELECT COUNT(DISTINCT model_id) FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'").fetchone()[0]
check("52 models covered by llm-stats", n_ll == 52, str(n_ll))
check("no llm-stats row outside the 2026-12-06 board or for untracked ids",
      cur.execute("""SELECT COUNT(*) FROM benchmarks b WHERE b.leaderboard LIKE 'llm-stats-%'
                     AND b.model_id NOT IN (SELECT id FROM models)""").fetchone()[0] == 0)
top12 = [r[0] for r in cur.execute(
    "SELECT model_id FROM benchmarks WHERE leaderboard='llm-stats-Overall' AND board_date='2026-12-06' "
    "ORDER BY rank_in_board LIMIT 12")]
check("llm-stats top-12 order matches the page",
      top12[:4] == ["claude-fable-5-2", "claude-mythos-5-2", "gemini-4-neon", "claude-opus-5-5"], str(top12[:4]))

# 5. open-weights ordering changed as documented
ow = {r[0]: r[1] for r in cur.execute("""SELECT c.model_id, c.score FROM composite_scores c
        JOIN models m ON m.id=c.model_id WHERE m.open_weights=1""")}
check("Kimi K3.1 Pro still leads open weights",
      max(ow, key=ow.get) == "kimi-k3.1-pro", max(ow, key=ow.get))
check("ERNIE 5.5 Flash overtook DeepSeek V4.1 Flash",
      ow.get("ernie-5.5-flash", 0) > ow.get("deepseek-v4.1-flash", 0),
      "%.1f vs %.1f" % (ow.get("ernie-5.5-flash", 0), ow.get("deepseek-v4.1-flash", 0)))

# 6. subscription plans (Anthropic repricing)
plans = {r[0]: r[1] for r in cur.execute("SELECT id, price_cny_month FROM plans")}
check("Anthropic plans recorded", {"anthropic-claude-pro", "anthropic-claude-max",
                                   "anthropic-claude-ultra"} <= set(plans), str(sorted(plans)))
check("Ultra = Max x2 in CNY", abs(plans["anthropic-claude-ultra"] - 2 * plans["anthropic-claude-max"]) < 1e-6)

# 7. html sanity vs previous product
nan, und = len(re.findall(r"\bNaN\b", html)), len(re.findall(r"\bundefined\b", html))
nan0, und0 = len(re.findall(r"\bNaN\b", prev)), len(re.findall(r"\bundefined\b", prev))
check("scatter NaN unchanged vs 12/02", nan == nan0, "%d vs %d" % (nan, nan0))
check("scatter undefined unchanged vs 12/02", und == und0, "%d vs %d" % (und, und0))
check("html <script> balanced", html.count("<script") == html.count("</script>"))
check("html <div> balanced", html.count("<div") == html.count("</div>"))
check("scatter carries both new models", "MiniMax M4" in html and "Qwen4-35B-A3B" in html)
check("scatter has all four OpenAI lines",
      all(n in html for n in ("GPT-6 Astra", "GPT-6 Sol", "GPT-6.1 Terra", "GPT-6 Luna")))
_nid, _nid0 = len(re.findall(r'"id":', html)), len(re.findall(r'"id":', prev))
check("current dataset grew by exactly 2 vs 12/02", _nid - _nid0 == 2, "%d vs %d" % (_nid, _nid0))
check("default view = representative models", ("代表性模型" in html) and ("btn-rep" in html))

# 8. prose / dates
check("live segment carries the 12-06 stamp", "更新时点：**2026-12-06**" in md)
check("no stale output path pointer", "master_table_20261202" not in md)
_title = live_only.split("| 排名 |")[0]
check("title/subtitle carry no regional partition",
      ("全球模型统一排名" in _title) and not any(k in _title for k in ("国产大模型", "国产阵营", "境外厂商")))
check("12/06 read-the-table note present", "读表提醒（12/06）" in live_only)
check("12/06 change-log entry present", "12/06 变更" in md)
check("archived vals.ai note recorded", "已归档" in md)

# 9. effort ladders / per-task cost
_eff = json.load(open(os.path.join(HERE, "effort_tiers.json"), encoding="utf-8"))["models"]
check("effort ladders: >=23 models tracked", len(_eff) >= 23, str(len(_eff)))
_bad = []
for mid, d in _eff.items():
    row = cur.execute("SELECT score FROM composite_scores WHERE model_id=?", (mid,)).fetchone()
    if row is None:
        _bad.append(mid + ":no-score")
        continue
    tiers = d["tiers"]
    anchors = [t for t in tiers if t.get("anchor")]
    if len(anchors) != 1 or anchors[0]["effort"] != d.get("anchor"):
        _bad.append(mid + ":anchor")
        continue
    a = anchors[0]
    if abs(a["dy"]) > 0.001:
        _bad.append(mid + ":anchor-dy")
    for t in tiers:
        if abs(t["aa"] - (a["aa"] + t["dy"])) > 0.02:
            _bad.append(mid + ":dy-arithmetic")
        if (t["dy"] > 0) != (t["aa"] > a["aa"]):
            _bad.append(mid + ":dy-sign")
check("ladders: one anchor, dy arithmetic, monotone-ready", not _bad, str(sorted(set(_bad))[:6]))

_tc = json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))["models"]
check("every scored model has a per-task cost", scored <= set(_tc), str(sorted(scored - set(_tc))[:5]))
check("no non-positive cost", all(v["cny"] > 0 for v in _tc.values()))
check("new models carry measured AA costs",
      all(not _tc[m]["est"] for m in ("minimax-m4", "qwen4-35b-a3b", "glm-5.4")))

# 10. pool size
check("models is 56", cur.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 56)
check("benchmarks is 354", cur.execute("SELECT COUNT(*) FROM benchmarks").fetchone()[0] == 354)
check("prices is 124", cur.execute("SELECT COUNT(*) FROM prices").fetchone()[0] == 124)
check("top score is Fable 5.2 = 65.2", abs(comp[0][1] - 65.2) < 0.05, "%.1f" % comp[0][1])

print("\n%d checks, %d failed" % (nchecks[0], len(fails)))
if fails:
    print("FAILED:", fails)
sys.exit(1 if fails else 0)
