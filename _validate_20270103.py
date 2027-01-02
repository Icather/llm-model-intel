# -*- coding: utf-8 -*-
"""Validation for the 2027-01-03 deliverable pair."""
import json
import os
import re
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "master_table_20270103.md")
HTML = os.path.join(HERE, "scatter_20270103.html")
PREV = os.path.join(HERE, "scatter_20261230.html")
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
check("composite count is 67", n_comp == 67, str(n_comp))
live_only = md.split("## 方法论与局限")[0]
check("no NaN / None in the live segment", "NaN" not in live_only and "None" not in live_only)
rank_block = md[md.find("# 大模型权威总表"):md.find("## 分项能力")]
widths = {len(l.split("|")) for l in rank_block.split("\n") if l.startswith("|")}
check("ranking table rows all have the same column count", len(widths) == 1, str(sorted(widths)))
odd = [i for i, l in enumerate(md.split("\n"), 1) if l.count("**") % 2]
check("bold markers balanced on every line", not odd, str(odd[:5]))

# 2. new model / fields
row = cur.execute("SELECT vendor_id, open_weights, license, is_latest, release_date, context_in, context_out, multimodal_in, total_params_b FROM models WHERE id='grok-5-beta'").fetchone()
check("grok-5-beta in pool (xai, ow=0, latest, 576k/128k, 1.8T)",
      row is not None and tuple(row) == ("xai", 0, "Proprietary", 1, "2026-12-31", 576000, 128000, 1, 1800.0), str(tuple(row) if row else None))
row = cur.execute("SELECT is_latest FROM models WHERE id='grok-4.7'").fetchone()
check("grok-4.7 is_latest=0", row and row[0] == 0)
row = cur.execute("SELECT is_latest FROM models WHERE id='hy4.1-flash'").fetchone()
check("hy4.1-flash is_latest=1", row and row[0] == 1)
check("hy4.1-flash now scored (49.4, n=1)", abs(dict(comp)["hy4.1-flash"] - 49.4) < 0.05 and cur.execute("SELECT n_sources FROM composite_scores WHERE model_id='hy4.1-flash'").fetchone()[0] == 1)
g = dict(comp)
check("grok-5-beta composite 59.6 rank 8 n=6", abs(g["grok-5-beta"] - 59.6) < 0.05 and [r[0] for r in comp].index("grok-5-beta") == 7 and cur.execute("SELECT n_sources FROM composite_scores WHERE model_id='grok-5-beta'").fetchone()[0] == 6)
check("grok-5-beta task_cost 12.492", abs(json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))["models"]["grok-5-beta"]["cny"] - 12.492) < 0.01)
check("grok-5-beta 4 effort tiers anchored medium", (lambda t: len(t) == 4 and t[1]["anchor"] and abs(t[1]["dy"]) < 1e-6)(json.load(open(os.path.join(HERE, "effort_tiers.json"), encoding="utf-8"))["models"]["grok-5-beta"]["tiers"]))
check("gemini-3-8-flash task cost doubled 12.5172", abs(json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))["models"]["gemini-3-8-flash"]["usd"] - 12.5172) < 0.01)
unrated = {r[0] for r in cur.execute("SELECT id FROM models WHERE id NOT IN (SELECT model_id FROM composite_scores)")}
check("unrated == {hy4-lite}", unrated == {"hy4-lite"}, str(sorted(unrated)))
unrated_sec = md.split("## 待评级")[1].split("## 选型结论")[0]
check("hy4-lite in unrated section", "Hy4 preview 轻量版" in unrated_sec or "混元 Hy4" in unrated_sec)
check("hy4.1-flash price row 0.5/0.02/2", cur.execute("SELECT COUNT(*) FROM prices WHERE model_id='hy4.1-flash' AND scenario='standard' AND input_per_m=0.5 AND cached_per_m=0.02 AND output_per_m=2.0").fetchone()[0] == 1)
check("grok-5-beta price rows USD 2/0.2/6 + CNY 14.2/42.6",
      cur.execute("SELECT COUNT(*) FROM prices WHERE model_id='grok-5-beta' AND scenario='standard' AND currency='USD' AND input_per_m=2.0 AND cached_per_m=0.2 AND output_per_m=6.0").fetchone()[0] == 1
      and cur.execute("SELECT COUNT(*) FROM prices WHERE model_id='grok-5-beta' AND scenario='estimated' AND currency='CNY' AND output_per_m=42.6").fetchone()[0] == 1)

# 3. boards
for lb, metric, ov, n, snap in (
        ("AA-v5.1-Intelligence", "intelligence_index", 1, 28, "2027-01-02"),
        ("AA-v2.1-CodingAgent", "coding_agent_index", 0, 31, "2027-01-02"),
        ("TerminalBench-4.1", "tb41_pct", 0, 44, "2026-12-22"),
        ("AA-TerminalBench-4.1", "aa_tb41_pct", 0, 32, "2027-01-02"),
        ("Arena-Code-WebDev", "arena_score", 0, 58, "2026-12-29"),
        ("Arena-Agent-Overall", "net_improvement_pct", 0, 52, "2026-12-28"),
        ("OpenDesign-Arena", "quality_score", 0, 22, "2027-01-02"),
        ("Vals-VibeCode-1.1.1", "vibe_code_pct", 0, 45, "2026-12-31"),
        ("Vals-ProgramBench", "raw_pass_pct", 0, 32, "2026-12-21")):
    r = cur.execute("SELECT COUNT(*), MIN(is_overall), MAX(is_overall), MIN(board_date), MAX(board_date) FROM benchmarks WHERE leaderboard=? AND metric=?", (lb, metric)).fetchone()
    check("board %s rows=%d ov=%d snap=%s" % (lb, n, ov, snap), tuple(r) == (n, ov, ov, snap, snap), str(tuple(r)))
check("llm-stats single board date 2027-01-03 (252 rows, 63 models)",
      tuple(cur.execute("SELECT COUNT(*), COUNT(DISTINCT model_id), MIN(board_date), MAX(board_date) FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'").fetchone()) == (252, 63, "2027-01-03", "2027-01-03"))
check("no old AA v4.2 rows", cur.execute("SELECT COUNT(*) FROM benchmarks WHERE leaderboard IN ('AA','AA-Coding-Index')").fetchone()[0] == 0)
check("no zombie double rows (model,lb,metric,date unique)",
      cur.execute("SELECT COUNT(*) FROM (SELECT model_id, leaderboard, metric, board_date, COUNT(*) c FROM benchmarks GROUP BY 1,2,3,4 HAVING c>1)").fetchone()[0] == 0)

# 4. subscription basis
sub = json.load(open(os.path.join(HERE, "subscription_quota.json"), encoding="utf-8"))
check("subscription_quota.json has points", len(sub["points"]) == 66, str(len(sub["points"])))
check("entry plans cover 24 models", len(sub["entry_plan"]) == 24, str(len(sub["entry_plan"])))
check("carbon entry d = 0.04406", abs(sub["entry_plan"]["gemini-4-carbon"]["d"] - 0.04406) < 1e-6, str(sub["entry_plan"]["gemini-4-carbon"]["d"]))
check("helium entry from google-ai-pro direct point d=0.0953", sub["entry_plan"]["gemini-helium"]["plan_id"] == "google-ai-pro" and abs(sub["entry_plan"]["gemini-helium"]["d"] - 0.0953) < 1e-6)
check("neon entry d=0.0733", abs(sub["entry_plan"]["gemini-4-neon"]["d"] - 0.0733) < 1e-6)
check("opus 5.6 entry d=0.01666", abs(sub["entry_plan"]["claude-opus-5-6"]["d"] - 0.01666) < 1e-6, str(sub["entry_plan"]["claude-opus-5-6"]["d"]))
check("gpt-6.3-astra entry d=0.0402 high", sub["entry_plan"]["gpt-6.3-astra"]["d"] == 0.0402 and sub["entry_plan"]["gpt-6.3-astra"]["confidence"] == "high")
three = {r[0] for r in cur.execute("SELECT id FROM models WHERE vendor_id IN ('anthropic','openai','google')")}
pe_models = {r[0] for r in cur.execute("SELECT DISTINCT model_id FROM prices WHERE scenario='plan_equiv'")}
check("plan_equiv covers all three-vendor priced models", (three - {"gpt-ada", "gpt-6.2-cyber"}) <= pe_models, str(sorted((three - {"gpt-ada", "gpt-6.2-cyber"}) - pe_models)))
r = cur.execute("SELECT output_per_m FROM prices WHERE model_id='gemini-4-carbon' AND scenario='plan_equiv'").fetchone()
check("carbon plan_equiv out = 6.2565", r and abs(r[0] - 6.2565) < 0.01, str(r[0] if r else None))
r = cur.execute("SELECT output_per_m FROM prices WHERE model_id='claude-opus-5-6' AND scenario='plan_equiv'").fetchone()
check("opus 5.6 plan_equiv out = 2.3657", r and abs(r[0] - 2.3657) < 0.01, str(r[0] if r else None))
check("gemini 3.8 flash plan_equiv out = 0.8933", abs(cur.execute("SELECT output_per_m FROM prices WHERE model_id='gemini-3-8-flash' AND scenario='plan_equiv'").fetchone()[0] - 0.8935) < 0.01)
check("plans table has 15 rows", cur.execute("SELECT COUNT(*) FROM plans").fetchone()[0] == 15)
_tc = json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))["models"]
check("27 models carry sub cost", sum(1 for v in _tc.values() if v.get("sub_cny")) == 27, str(sum(1 for v in _tc.values() if v.get("sub_cny"))))
check("carbon sub task cost 4.12", abs(_tc["gemini-4-carbon"]["sub_cny"] - 4.12) < 0.01, str(_tc["gemini-4-carbon"].get("sub_cny")))
check("helium sub task cost 1.543", abs(_tc["gemini-helium"]["sub_cny"] - 1.543) < 0.01, str(_tc["gemini-helium"].get("sub_cny")))
check("neon sub task cost 1.948", abs(_tc["gemini-4-neon"]["sub_cny"] - 1.948) < 0.01, str(_tc["gemini-4-neon"].get("sub_cny")))
check("opus 5.6 sub task cost 0.192", abs(_tc["claude-opus-5-6"]["sub_cny"] - 0.192) < 0.005, str(_tc["claude-opus-5-6"].get("sub_cny")))
check("gpt-6.2-cyber has no sub cost", "sub_cny" not in _tc.get("gpt-6.2-cyber", {}))
check("gpt-ada absent from task_cost", "gpt-ada" not in _tc)

# 4b. price corrections
r = cur.execute("SELECT input_per_m, cached_per_m, output_per_m FROM prices WHERE model_id='gemini-3-8-flash' AND scenario='standard' AND currency='USD'").fetchone()
check("gemini 3.8 flash USD standard 1.5/0.15/7.5", r and tuple(r) == (1.5, 0.15, 7.5), str(tuple(r) if r else None))
r = cur.execute("SELECT input_per_m, output_per_m FROM prices WHERE model_id='gemini-3-8-flash' AND scenario='estimated' AND currency='CNY'").fetchone()
check("gemini 3.8 flash CNY estimated 10.65/53.25", r and tuple(r) == (10.65, 53.25), str(tuple(r) if r else None))
r = cur.execute("SELECT cached_per_m FROM prices WHERE model_id='claude-sonnet-5-6' AND scenario='standard' AND currency='USD'").fetchone()
check("sonnet 5.6 cached read 0.10", r and r[0] == 0.10, str(r[0] if r else None))
r = cur.execute("SELECT cached_per_m FROM prices WHERE model_id='claude-sonnet-5-5' AND scenario='standard' AND currency='USD'").fetchone()
check("sonnet 5.5 cached read 0.10", r and r[0] == 0.10, str(r[0] if r else None))
r = cur.execute("SELECT promo_until FROM prices WHERE model_id='hy4' AND scenario='promo'").fetchone()
check("hy4 promo extended to 2027-03-31", r and r[0] == "2027-03-31", str(r[0] if r else None))

# 5. prose / dates
check("live segment carries the 01-03 stamp", "更新时点：**2027-01-03**" in md)
check("no stale output path pointer", "master_table_20261230" not in md)
_title = live_only.split("| 排名 |")[0]
check("title/subtitle carry no regional partition",
      ("全球模型统一排名" in _title) and not any(k in _title for k in ("国产大模型", "国产阵营", "境外厂商")))
check("01/03 read-the-table note present", "读表提醒（01/03）" in live_only)
check("01/03 change-log entry present (exactly once)", md.count("01/03 变更") == 1, str(md.count("01/03 变更")))
check("subscription section present", "## 订阅套餐与订阅 token 额度" in md)
check("price column shows subscription monthly fee for 三 vendors", "¥142/月" in md and "¥710/月" in md)
check("archived vals.ai note recorded", "已归档" in md)
pos_sec = md.split("## 选型结论")[0].split("| 排名 |")[1]
check("no 12/30 board claims left in POS", "12/30 板" not in pos_sec)
check("no 12/30 board claims left in live", "12/30 板" not in live_only)
check("POS has Grok 5 Beta", "Grok 5 Beta" in pos_sec)
check("POS has Hy4.1 flash", "Hy4.1 flash" in pos_sec)
check("old 'Grok 4.8 / Grok 5 均未发布' removed", "均未发布" not in pos_sec)

# 6. html sanity
nan, und = len(re.findall(r"\bNaN\b", html)), len(re.findall(r"\bundefined\b", html))
nan0, und0 = len(re.findall(r"\bNaN\b", prev)), len(re.findall(r"\bundefined\b", prev))
check("scatter NaN unchanged vs 12/30", nan == nan0, "%d vs %d" % (nan, nan0))
check("scatter undefined unchanged vs 12/30", und == und0, "%d vs %d" % (und, und0))
check("html <script> balanced", html.count("<script") == html.count("</script>"))
check("html <div> balanced", html.count("<div") == html.count("</div>"))
check("scatter footnote lists GPT-Ada (scored but unpriced)", "GPT-Ada" in html)
check("scatter unrated lists Hy4 lite", "Hy4 preview 轻量版" in html or "Hy4 lite" in html or "hy4-lite" in html)
check("scatter has all four OpenAI lines",
      all(n in html for n in ("GPT-6 Astra", "GPT-6 Sol", "GPT-6.1 Terra", "GPT-6 Luna")))
check("scatter carries new date", "2027-01-03" in html)
check("scatter mentions subscription basis in note", "订阅" in html)
check("default view = representative models", ("代表性模型" in html) and ("btn-rep" in html))
check("new anthropic reps present", ("claude-opus-5-6" in html) and ("claude-sonnet-5-6" in html))
check("grok-5-beta in scatter", "grok-5-beta" in html and "Grok 5 Beta" in html)

# 7. effort ladders
_eff = json.load(open(os.path.join(HERE, "effort_tiers.json"), encoding="utf-8"))["models"]
check("effort ladders: 27 models", len(_eff) == 27, str(len(_eff)))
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
check("gemini 3.8 flash effort costs doubled", [t["cost_per_task"] for t in _eff["gemini-3-8-flash"]["tiers"]] == [12.5172, 15.532], str([t["cost_per_task"] for t in _eff["gemini-3-8-flash"]["tiers"]]))

# 8. pool size / top ranks
check("models is 68", cur.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 68)
check("benchmarks is 710", cur.execute("SELECT COUNT(*) FROM benchmarks").fetchone()[0] == 710)
check("prices is 149", cur.execute("SELECT COUNT(*) FROM prices").fetchone()[0] == 149)
check("sources is 450", cur.execute("SELECT COUNT(*) FROM sources").fetchone()[0] == 450)
check("signals is 613", cur.execute("SELECT COUNT(*) FROM community_signals").fetchone()[0] == 613)
check("top score is Fable 5.2 = 64.6", abs(comp[0][1] - 64.6) < 0.05, "%.1f" % comp[0][1])
check("Claude Opus 5.6 is rank 2", comp[1][0] == "claude-opus-5-6", comp[1][0])
check("GPT-6.3 Astra is rank 3", comp[2][0] == "gpt-6.3-astra", comp[2][0])
check("kimi-k3.2-flash composite 51.7 & 9 sources", abs(dict(comp)["kimi-k3.2-flash"] - 51.7) < 0.05 and cur.execute("SELECT n_sources FROM composite_scores WHERE model_id='kimi-k3.2-flash'").fetchone()[0] == 9, str(dict(comp)["kimi-k3.2-flash"]))
check("muse-glimmer-1-5 composite 40.7", abs(dict(comp)["muse-glimmer-1-5"] - 40.7) < 0.05, str(dict(comp)["muse-glimmer-1-5"]))
check("grok-4.7 composite 46.5", abs(dict(comp)["grok-4.7"] - 46.5) < 0.05, str(dict(comp)["grok-4.7"]))

print("\n%d checks, %d failed" % (nchecks[0], len(fails)))
if fails:
    print("FAILED:", fails)
sys.exit(1 if fails else 0)
