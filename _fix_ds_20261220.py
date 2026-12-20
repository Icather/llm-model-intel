# -*- coding: utf-8 -*-
"""Fix 2026-12-20: db model `deepseek-v4.1-flash` must take the -1017 board entry."""
import json
import sqlite3

rows = json.load(open("_ls_parsed_20261220.json", encoding="utf-8"))
by_id = {r["model_id"]: r for r in rows}
rank_of = {r["model_id"]: i for i, r in enumerate(rows, 1)}
DIMS = [("llm-stats-Overall", "ts_overall", "index_general", 1),
        ("llm-stats-Reasoning", "ts_reasoning", "index_reasoning", 0),
        ("llm-stats-Coding", "ts_coding", "index_code", 0),
        ("llm-stats-Agent", "ts_agent", "index_agents", 0)]
src = by_id["deepseek-v4.1-flash-1017"]
new_rows = []
for lb, met, fld, ov in DIMS:
    v = src.get(fld)
    if v is None:
        continue
    new_rows.append({"model_id": "deepseek-v4.1-flash", "leaderboard": lb, "metric": met, "value": v,
                     "board_date": "2026-12-20", "confidence": "verified", "is_overall": ov,
                     "rank_in_board": rank_of["deepseek-v4.1-flash-1017"], "n_in_board": len(rows),
                     "source_url": "https://llm-stats.com/leaderboards/llm-leaderboard"})

ls_rows = json.load(open("_ls_rows_20261220.json", encoding="utf-8"))
ls_rows = [x for x in ls_rows if x["model_id"] != "deepseek-v4.1-flash"] + new_rows
json.dump(ls_rows, open("_ls_rows_20261220.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

b = json.load(open("baseline.json", encoding="utf-8"))
b["benchmarks"] = [x for x in b["benchmarks"]
                   if not (x["model_id"] == "deepseek-v4.1-flash" and str(x["leaderboard"]).startswith("llm-stats"))]
b["benchmarks"].extend(new_rows)
json.dump(b, open("baseline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

con = sqlite3.connect("llm_intel.db")
con.execute("DELETE FROM benchmarks WHERE model_id='deepseek-v4.1-flash' AND leaderboard LIKE 'llm-stats-%'")
con.commit()
con.close()
print("fixed deepseek-v4.1-flash ->", [round(x["value"], 2) for x in new_rows], "rank", rank_of["deepseek-v4.1-flash-1017"])
