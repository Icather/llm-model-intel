# -*- coding: utf-8 -*-
"""Validation for the 2026-12-02 deliverable pair."""
import json
import os
import re
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "master_table_20261202.md")
HTML = os.path.join(HERE, "scatter_20261202.html")
PREV = os.path.join(HERE, "scatter_20261129.html")
DB = os.path.join(HERE, "llm_intel.db")

fails = []
nchecks = [0]


def check(name, cond, detail=""):
    nchecks[0] += 1
    print("%-4s %-58s %s" % ("PASS" if cond else "FAIL", name, detail))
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

# 1. structure
numbered = [l for l in md.split("\n") if l.startswith("|") and l.split("|")[1].strip().isdigit()]
check("numbered rows == composite_scores", len(numbered) == n_comp, "%d vs %d" % (len(numbered), n_comp))
check("composite count is 51", n_comp == 51, str(n_comp))
live_only = md.split("## 方法论与局限")[0]
check("no NaN / None in the live segment", "NaN" not in live_only and "None" not in live_only)

rank_block = md[md.find("# 大模型权威总表"):md.find("## 分项能力")]
widths = {len(l.split("|")) for l in rank_block.split("\n") if l.startswith("|")}
check("ranking table rows all have the same column count", len(widths) == 1, str(sorted(widths)))

# every line keeps bold markers balanced (POS fallback used to truncate a "**")
odd = [i for i, l in enumerate(md.split("\n"), 1) if l.count("**") % 2]
check("bold markers balanced on every line", not odd, str(odd[:5]))

# 2. today's price event: Gemini 4 Carbon / Argon stepped up on 12-01
for mid, api_out, plan_out in (("gemini-4-carbon", 142.0, 8.236), ("gemini-4-argon", 142.0, 8.236)):
    std = cur.execute("""SELECT input_per_m, cached_per_m, output_per_m FROM prices
                         WHERE model_id=? AND scenario='standard' AND currency='USD'""", (mid,)).fetchone()
    check("%s standard USD 4/0.2/20" % mid,
          std and (abs(std[0] - 4.0) < 1e-6 and abs(std[1] - 0.2) < 1e-6 and abs(std[2] - 20.0) < 1e-6),
          str(tuple(std) if std else "none"))
    api = cur.execute("""SELECT output_per_m FROM prices WHERE model_id=?
                         AND scenario='estimated' AND currency='CNY'""", (mid,)).fetchone()
    check("%s estimated CNY output 142" % mid, api and abs(api[0] - api_out) < 0.01, api[0] if api else "none")
    pe = cur.execute("""SELECT output_per_m FROM prices WHERE model_id=?
                        AND scenario='plan_equiv' AND currency='CNY'""", (mid,)).fetchone()
    check("%s plan_equiv output 8.236" % mid, pe and abs(pe[0] - plan_out) < 0.01, pe[0] if pe else "none")
    check("%s has exactly 3 price rows (no zombie)" % mid,
          cur.execute("SELECT COUNT(*) FROM prices WHERE model_id=?", (mid,)).fetchone()[0] == 3)

check("Carbon row shows the new API price, not 71",
      any(l.startswith("| 7 ") and "| 142 |" in l for l in md.split("\n")), "")
check("Argon row shows the new API price, not 71",
      any(l.startswith("| 13 ") and "| 142 |" in l for l in md.split("\n")), "")
_carb_pos = [l for l in md.split("\n") if l.startswith("| 7 ")][0]
check("Carbon POS column no longer advertises $2/$10", "$2/$10" not in _carb_pos, _carb_pos[-60:])
check("price-step notice is in the live segment", "读表提醒（12/02）" in live_only)
check("live segment states the 100% step-up", "翻倍" in live_only and "$4/$20" in live_only)

# unchanged siblings
for mid, o in (("gemini-4-neon", 15.0), ("gemini-4-hydrogen", 7.5)):
    v = cur.execute("""SELECT output_per_m FROM prices WHERE model_id=? AND scenario='standard'
                       AND currency='USD'""", (mid,)).fetchone()
    check("%s standard output untouched" % mid, v and abs(v[0] - o) < 1e-6, "%s" % (v[0] if v else "none"))

# 3. llm-stats board is still a single, uniform 11/22 board
boards = {r[0] for r in cur.execute("SELECT DISTINCT board_date FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'")}
check("llm-stats has a single board date", boards == {"2026-11-22"}, str(sorted(boards)))
n_ll = cur.execute("SELECT COUNT(DISTINCT model_id) FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'").fetchone()[0]
check("only ernie-5.1 lacks llm-stats coverage",
      {r[0] for r in comp} - {r[0] for r in cur.execute(
          "SELECT DISTINCT model_id FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'")} == {"ernie-5.1"},
      str(n_ll))

# scores identical to the 11/29 snapshot (no board change -> zero drift)
snap = json.load(open(os.path.join(HERE, "_snap_scores_20261129.json"), encoding="utf-8"))
names = {r[0]: r[1] for r in cur.execute(
    "SELECT m.name, c.score FROM composite_scores c JOIN models m ON m.id=c.model_id")}
drift = {k: round(abs(v - snap[k]), 2) for k, v in names.items() if k in snap and abs(v - snap[k]) > 0.05}
check("composite scores identical to the 11/29 snapshot", not drift, str(drift))

# 4. plan_equiv coverage & ordering
plan = {r[0]: r[1] for r in cur.execute(
    "SELECT model_id, output_per_m FROM prices WHERE scenario='plan_equiv' AND currency='CNY'")}
_sub = {r[0] for r in cur.execute(
    "SELECT id FROM models WHERE vendor_id IN ('openai','anthropic','google')")}
_scored = {r[0] for r in comp}
miss = sorted(_sub & _scored - set(plan))
check("every OpenAI/Anthropic/Google model has a plan_equiv price", not miss, str(miss[:5]))
api = {r[0]: r[1] for r in cur.execute(
    "SELECT model_id, output_per_m FROM prices WHERE currency='CNY' AND scenario='estimated'")}
bad = [m for m in plan if m in api and not plan[m] < api[m]]
check("every plan_equiv output price < its API price", not bad, str(bad))
xai_meta = cur.execute("""SELECT COUNT(*) FROM prices p JOIN models m ON m.id=p.model_id
                          WHERE p.scenario='plan_equiv' AND m.vendor_id IN ('xai','meta')""").fetchone()[0]
check("xai / meta have no plan_equiv row", xai_meta == 0, str(xai_meta))

# 5. html sanity vs previous product
nan, und = len(re.findall(r"\bNaN\b", html)), len(re.findall(r"\bundefined\b", html))
nan0, und0 = len(re.findall(r"\bNaN\b", prev)), len(re.findall(r"\bundefined\b", prev))
check("scatter NaN unchanged vs 11/29", nan == nan0, "%d vs %d" % (nan, nan0))
check("scatter undefined unchanged vs 11/29", und == und0, "%d vs %d" % (und, und0))
check("html <script> balanced", html.count("<script") == html.count("</script>"))
check("html <div> balanced", html.count("<div") == html.count("</div>"))

# 6. prose / dates
check("live segment carries the 12-02 stamp", "更新时点：**2026-12-02**" in md)
check("no stale output path pointer", "master_table_20261129" not in md)
check("no regional split wording in the title", "国产" not in md.split("## 方法论与局限")[0].replace("国产模型", ""))
check("Carbon still plotted in the scatter", "Gemini 4 Carbon" in html)
check("scatter has all four OpenAI lines",
      all(n in html for n in ("GPT-6 Astra", "GPT-6 Sol", "GPT-6.1 Terra", "GPT-6 Luna")))
check("current dataset is >= 51 models", len(re.findall(r'"id":', html)) >= 51)
check("default view = representative models", ("代表性模型" in html) and ("btn-rep" in html))

# 7. effort ladders / per-task cost untouched
_eff = json.load(open(os.path.join(HERE, "effort_tiers.json"), encoding="utf-8"))["models"]
check("effort ladders: >=20 models tracked", len(_eff) >= 20, str(len(_eff)))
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

_tc = json.load(open(os.path.join(HERE, "task_cost.json"), encoding="utf-8"))
_tcm = _tc["models"]
check("every scored model has a per-task cost", set(_scored) <= set(_tcm),
      str(sorted(set(_scored) - set(_tcm))[:5]))
check("no non-positive cost", all(v["cny"] > 0 for v in _tcm.values()))
check("x axis is per-task cost", "单任务成本" in html)
_g = open(os.path.join(HERE, "gen_scatter.py"), encoding="utf-8").read()
check("scatter x comes from cost", "x:PX(p.cost)" in _g and "x:PX(p.price)" not in _g)

# 8. pool size / no new model today
check("models still 54", cur.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 54)
check("benchmarks still 346", cur.execute("SELECT COUNT(*) FROM benchmarks").fetchone()[0] == 346)
check("prices still 120", cur.execute("SELECT COUNT(*) FROM prices").fetchone()[0] == 120)
check("glm-5.4 still unrated", cur.execute(
    "SELECT COUNT(*) FROM composite_scores WHERE model_id='glm-5.4'").fetchone()[0] == 0)
check("glm-5.4 sits in the unrated section", "GLM-5.4" in md.split("## 待评级")[1].split("## 选型结论")[0])
check("top score unchanged (Fable 5.2 = 64.9)", abs(comp[0][1] - 64.9) < 0.05, "%.1f" % comp[0][1])

print("\n%d checks, %d failed" % (nchecks[0], len(fails)))
if fails:
    print("FAILED:", fails)
sys.exit(1 if fails else 0)
