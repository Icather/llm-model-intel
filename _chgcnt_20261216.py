# -*- coding: utf-8 -*-
import sqlite3
con = sqlite3.connect("llm_intel.db")
DIMS = ["llm-stats-Overall", "llm-stats-Reasoning", "llm-stats-Coding", "llm-stats-Agent"]
new = {}
for mid, lb, v in con.execute("SELECT model_id, leaderboard, value FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'"):
    if lb in DIMS and v is not None:
        new.setdefault(mid, {})[lb] = v
old = {}
import json
ob = json.load(open("baseline.json.bak_20261216", encoding="utf-8"))
for x in ob["benchmarks"]:
    if x["leaderboard"] in DIMS and x["value"] is not None:
        old.setdefault(x["model_id"], {})[x["leaderboard"]] = x["value"]
chg_models = 0
chg_fields = 0
mx = (0, None, None)
mn = (0, None, None)
for m in new:
    if m == "deepseek-v4.1-flash-1214":
        continue
    o = old.get(m, {})
    any_chg = False
    for lb in DIMS:
        if lb in new[m] and lb in o:
            d = new[m][lb] - o[lb]
            if abs(d) > 0.004:
                any_chg = True
                chg_fields += 1
                if d < mx[0]:
                    mx = (d, m, lb)
                if d > mn[0]:
                    mn = (d, m, lb)
    if any_chg:
        chg_models += 1
print("changed models:", chg_models, "of", len(new) - 1, "changed fields:", chg_fields)
print("most negative:", mx, "most positive:", mn)
print("total llm-stats rows in db:", con.execute("SELECT COUNT(*) FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'").fetchone()[0])
print("distinct board dates:", con.execute("SELECT board_date, COUNT(*) FROM benchmarks GROUP BY board_date").fetchall()[:10])
print("benchmarks total:", con.execute("SELECT COUNT(*) FROM benchmarks").fetchone()[0])
# how many models have no change
same = [m for m in new if m != "deepseek-v4.1-flash-1214" and all(abs(new[m][lb] - old[m][lb]) < 0.005 for lb in DIMS if lb in new[m] and lb in old.get(m, {}))]
print("unchanged models:", same)
