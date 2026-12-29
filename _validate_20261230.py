# -*- coding: utf-8 -*-
"""Validation for the 2026-12-30 deliverable pair."""
import json
import os
import re
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "master_table_20261230.md")
HTML = os.path.join(HERE, "scatter_20261230.html")
PREV = os.path.join(HERE, "scatter_20261227.html")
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

# 2. new model / fields
row = cur.execute("SELECT vendor_id, open_weights, license, is_latest, release_date FROM models WHERE id='hy4.1-flash'").fetchone()
check("hy4.1-flash in pool (tencent, ow=1, latest)", row is not None and row[0] == "tencent" and row[1] == 1 and row[2].startswith("Tencent Hy License") and row[3] == 1 and row[4] == "2026-12-24", str(tuple(row) if row else None))
check("hy4.1-flash is unrated (no composite)", "hy4.1-flash" not in scored)
row = cur.execute("SELECT is_latest FROM models WHERE id='hy4-flash'").fetchone()
check("hy4-flash is_latest=0", row and row[0] == 0)
row = cur.execute("SELECT open_weights, license FROM models WHERE id='glm-5.4'").fetchone()
check("glm-5.4 open_weights=1 & GLM-5.4 License", row and row[0] == 1 and row[1].startswith("GLM-5.4 License"), str(tuple(row)))
row = cur.execute("SELECT open_weights FROM models WHERE id='kimi-k3.2-flash'").fetchone()
check("kimi-k3.2-flash still open_weights=0", row and row[0] == 0)
unrated = {r[0] for r in cur.execute("SELECT id FROM models WHERE id NOT IN (SELECT model_id FROM composite_scores)")}
check("unrated == {hy4-lite, hy4.1-flash}", unrated == {"hy4-lite", "hy4.1-flash"}, str(sorted(unrated)))
unrated_sec = md.split("## 待评级")[1].split("## 选型结论")[0]
check("hy4.1-flash in unrated section", "混元 Hy4.1 flash" in unrated_sec)
check("hy4.1-flash price row 0.5/0.02/2", cur.execute("SELECT COUNT(*) FROM prices WHERE model_id='hy4.1-flash' AND scenario='standard' AND input_per_m=0.5 AND cached_per_m=0.02 AND output_per_m=2.0").fetchone()[0] == 1)
check("hy4.1-flash task_cost estimated 1.039", abs(json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))["models"]["hy4.1-flash"]["cny"] - 1.039) < 0.001)

# 3. boards
for lb, metric, ov, n in (
        ("AA-v5.1-Intelligence", "intelligence_index", 1, 28),
        ("AA-v2.1-CodingAgent", "coding_agent_index", 0, 31),
        ("TerminalBench-4.1", "tb41_pct", 0, 44),
        ("AA-TerminalBench-4.1", "aa_tb41_pct", 0, 32),
        ("Arena-Code-WebDev", "arena_score", 0, 56),
        ("Arena-Agent-Overall", "net_improvement_pct", 0, 51),
        ("OpenDesign-Arena", "quality_score", 0, 22),
        ("Vals-VibeCode-1.1.1", "vibe_code_pct", 0, 44),
        ("Vals-ProgramBench", "raw_pass_pct", 0, 32)):
    r = cur.execute("SELECT COUNT(*), MIN(is_overall), MAX(is_overall) FROM benchmarks WHERE leaderboard=? AND metric=?", (lb, metric)).fetchone()
    check("board %s rows=%d ov=%d" % (lb, n, ov), r[0] == n and r[1] == ov and r[2] == ov, str(tuple(r)))
check("llm-stats single board date 2026-12-30 (248 rows, 62 models)",
      tuple(cur.execute("SELECT COUNT(*), COUNT(DISTINCT model_id), MIN(board_date), MAX(board_date) FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'").fetchone()) == (248, 62, "2026-12-30", "2026-12-30"))
check("no old AA v4.2 rows", cur.execute("SELECT COUNT(*) FROM benchmarks WHERE leaderboard IN ('AA','AA-Coding-Index')").fetchone()[0] == 0)
check("no zombie double rows (model,lb,metric,date unique)",
      cur.execute("SELECT COUNT(*) FROM (SELECT model_id, leaderboard, metric, board_date, COUNT(*) c FROM benchmarks GROUP BY 1,2,3,4 HAVING c>1)").fetchone()[0] == 0)

# 4. subscription basis
sub = json.load(open(os.path.join(HERE, "subscription_quota.json"), encoding="utf-8"))
check("subscription_quota.json has points", len(sub["points"]) >= 40, str(len(sub["points"])))
check("entry plans cover >= 20 models", len(sub["entry_plan"]) >= 20, str(len(sub["entry_plan"])))
check("carbon entry d = 0.04406", abs(sub["entry_plan"]["gemini-4-carbon"]["d"] - 0.04406) < 1e-6, str(sub["entry_plan"]["gemini-4-carbon"]["d"]))
check("helium entry from google-ai-pro direct point", sub["entry_plan"]["gemini-helium"]["plan_id"] == "google-ai-pro" and abs(sub["entry_plan"]["gemini-helium"]["d"] - 0.05686) < 1e-6)
check("opus 5.6 entry d unchanged 0.01567", abs(sub["entry_plan"]["claude-opus-5-6"]["d"] - 0.01567) < 1e-6)
three = {r[0] for r in cur.execute("SELECT id FROM models WHERE vendor_id IN ('anthropic','openai','google')")}
pe_models = {r[0] for r in cur.execute("SELECT DISTINCT model_id FROM prices WHERE scenario='plan_equiv'")}
check("plan_equiv covers all three-vendor priced models", (three - {"gpt-ada", "gpt-6.2-cyber"}) <= pe_models, str(sorted((three - {"gpt-ada", "gpt-6.2-cyber"}) - pe_models)))
r = cur.execute("SELECT output_per_m FROM prices WHERE model_id='gemini-4-carbon' AND scenario='plan_equiv'").fetchone()
check("carbon plan_equiv out = 6.2565", r and abs(r[0] - 6.2565) < 0.01, str(r[0] if r else None))
r = cur.execute("SELECT output_per_m FROM prices WHERE model_id='claude-opus-5-6' AND scenario='plan_equiv'").fetchone()
check("opus 5.6 plan_equiv out = 2.2251", r and abs(r[0] - 2.2251) < 0.02, str(r[0] if r else None))
check("plans table has 15 rows", cur.execute("SELECT COUNT(*) FROM plans").fetchone()[0] == 15)
_tc = json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))["models"]
check("27 models carry sub cost", sum(1 for v in _tc.values() if v.get("sub_cny")) == 27, str(sum(1 for v in _tc.values() if v.get("sub_cny"))))
check("carbon sub task cost 4.12", abs(_tc["gemini-4-carbon"]["sub_cny"] - 4.12) < 0.01, str(_tc["gemini-4-carbon"].get("sub_cny")))
check("helium sub_src is sub-measured", _tc["gemini-helium"]["sub_src"].startswith("sub-measured"), _tc["gemini-helium"]["sub_src"])
check("opus 5.6 sub task cost (0.181)", abs(_tc["claude-opus-5-6"]["sub_cny"] - 0.181) < 0.005, str(_tc["claude-opus-5-6"].get("sub_cny")))
check("gpt-6.2-cyber has no sub cost", "sub_cny" not in _tc.get("gpt-6.2-cyber", {}))
check("gpt-ada absent from task_cost", "gpt-ada" not in _tc)

# 5. prose / dates
check("live segment carries the 12-30 stamp", "更新时点：**2026-12-30**" in md)
check("no stale output path pointer", "master_table_20261227" not in md)
_title = live_only.split("| 排名 |")[0]
check("title/subtitle carry no regional partition",
      ("全球模型统一排名" in _title) and not any(k in _title for k in ("国产大模型", "国产阵营", "境外厂商")))
check("12/30 read-the-table note present", "读表提醒（12/30）" in live_only)
check("12/30 change-log entry present (exactly once)", md.count("12/30 变更") == 1, str(md.count("12/30 变更")))
check("subscription section present", "## 订阅套餐与订阅 token 额度" in md)
check("price column shows subscription monthly fee for 三 vendors", "¥142/月" in md and "¥710/月" in md)
check("archived vals.ai note recorded", "已归档" in md)
pos_sec = md.split("## 选型结论")[0].split("| 排名 |")[1]
check("no 12/27 board claims left in POS", "12/27 板" not in pos_sec)
check("no stale 'GLM-5.4 ... 仍列待评级' in POS", "仍列「待评级」" not in pos_sec)

# 6. html sanity
nan, und = len(re.findall(r"\bNaN\b", html)), len(re.findall(r"\bundefined\b", html))
nan0, und0 = len(re.findall(r"\bNaN\b", prev)), len(re.findall(r"\bundefined\b", prev))
check("scatter NaN unchanged vs 12/27", nan == nan0, "%d vs %d" % (nan, nan0))
check("scatter undefined unchanged vs 12/27", und == und0, "%d vs %d" % (und, und0))
check("html <script> balanced", html.count("<script") == html.count("</script>"))
check("html <div> balanced", html.count("<div") == html.count("</div>"))
check("scatter footnote lists GPT-Ada (scored but unpriced)", "GPT-Ada" in html)
check("scatter unrated lists Hy4.1 flash / Hy4 lite", "Hy4.1 flash" in html or "hy4.1-flash" in html)
check("scatter has all four OpenAI lines",
      all(n in html for n in ("GPT-6 Astra", "GPT-6 Sol", "GPT-6.1 Terra", "GPT-6 Luna")))
check("scatter carries new date", "2026-12-30" in html)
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
check("ladders: one anchor, dy arithmetic", not _bad, str(sorted(set(_bad))[:6]))

# 8. pool size
check("models is 67", cur.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 67)
check("benchmarks is 702", cur.execute("SELECT COUNT(*) FROM benchmarks").fetchone()[0] == 702)
check("prices is 147", cur.execute("SELECT COUNT(*) FROM prices").fetchone()[0] == 147)
check("sources is 440", cur.execute("SELECT COUNT(*) FROM sources").fetchone()[0] == 440)
check("signals is 600", cur.execute("SELECT COUNT(*) FROM community_signals").fetchone()[0] == 600)
check("top score is Fable 5.2 = 65.0", abs(comp[0][1] - 65.0) < 0.05, "%.1f" % comp[0][1])
check("Claude Opus 5.6 is rank 2", comp[1][0] == "claude-opus-5-6", comp[1][0])
check("GPT-6.3 Astra is rank 3", comp[2][0] == "gpt-6.3-astra", comp[2][0])
check("deepseek-v4.1-flash-1214 composite 49.9", abs(dict(comp)["deepseek-v4.1-flash-1214"] - 49.9) < 0.05)
check("kimi-k3.2-flash composite 51.2 & 8 sources", abs(dict(comp)["kimi-k3.2-flash"] - 51.2) < 0.05 and cur.execute("SELECT n_sources FROM composite_scores WHERE model_id='kimi-k3.2-flash'").fetchone()[0] == 8, str(dict(comp)["kimi-k3.2-flash"]))
check("kimi-k3.2-flash now has 4 llm-stats rows", cur.execute("SELECT COUNT(*) FROM benchmarks WHERE model_id='kimi-k3.2-flash' AND leaderboard LIKE 'llm-stats-%'").fetchone()[0] == 4)
check("kimi-k3.2-flash USD standard price row exists", cur.execute("SELECT COUNT(*) FROM prices WHERE model_id='kimi-k3.2-flash' AND currency='USD' AND scenario='standard' AND output_per_m=1.2").fetchone()[0] == 1)
check("kimi-k3.2-flash composite rank 27", [r[0] for r in comp].index("kimi-k3.2-flash") == 26)
check("minimax-m4 composite 51.3", abs(dict(comp)["minimax-m4"] - 51.3) < 0.05)

print("\n%d checks, %d failed" % (nchecks[0], len(fails)))
if fails:
    print("FAILED:", fails)
sys.exit(1 if fails else 0)
