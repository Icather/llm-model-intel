# -*- coding: utf-8 -*-
"""Apply 2026-12-20 llm-stats board refresh to baseline (preview or live)."""
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
b = json.load(open("baseline.json", encoding="utf-8"))
rows = json.load(open("_ls_rows_20261220.json", encoding="utf-8"))
REFRESHED = sorted({x["model_id"] for x in rows})
b["benchmarks"] = [x for x in b["benchmarks"]
                   if not (str(x["leaderboard"]).startswith("llm-stats") and x["model_id"] in REFRESHED)]
have = {(x["model_id"], x["leaderboard"], x["metric"], x.get("board_date")) for x in b["benchmarks"]}
added = 0
for x in rows:
    k = (x["model_id"], x["leaderboard"], x["metric"], x["board_date"])
    if k in have:
        continue
    b["benchmarks"].append(x)
    have.add(k)
    added += 1
json.dump(b, open("baseline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("refreshed models", len(REFRESHED), "added", added, "bench now", len(b["benchmarks"]))
