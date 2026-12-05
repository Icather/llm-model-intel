# -*- coding: utf-8 -*-
"""Scan new llm-stats board: recent releases from tracked vendors + full DB diff stats."""
import json
import sqlite3
from collections import Counter

rows = json.load(open("_ls_parsed_20261206.json", encoding="utf-8"))
ORG = {"anthropic": "anthropic", "openai": "openai", "xai": "xai", "google": "google",
       "meta": "meta", "zhipu": "zhipu", "z-ai": "zhipu", "z.ai": "zhipu",
       "alibaba": "alibaba", "tencent": "tencent", "deepseek": "deepseek",
       "moonshot": "moonshot", "moonshot ai": "moonshot", "bytedance": "bytedance",
       "xiaomi": "xiaomi", "baidu": "baidu", "minimax": "minimax"}

print("total rows:", len(rows))
print("\n=== release_date >= 2026-11-20, all orgs ===")
for i, r in enumerate(rows, 1):
    d = r.get("release_date") or ""
    if d >= "2026-11-20":
        ov = ORG.get((r.get("organization") or "").strip().lower(), "")
        print("#%-4d %-34s %-12s %-12s OVR=%-6s REA=%-6s COD=%-6s AGT=%-6s lic=%-14s $%s/$%s" % (
            i, r["name"][:34], r.get("organization"), ("TRACKED:" + ov) if ov else "out-of-lib",
            r.get("index_general"), r.get("index_reasoning"), r.get("index_code"),
            r.get("index_agents"), (r.get("license") or "-")[:14],
            r.get("input_price"), r.get("output_price")))

print("\n=== org census ===")
for k, v in Counter([(r.get("organization") or "?") for r in rows]).most_common(40):
    print("  %-20s %d" % (k, v))

con = sqlite3.connect("llm_intel.db")
cur = con.cursor()
boards = cur.execute("SELECT board_date, COUNT(*) FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%' GROUP BY board_date").fetchall()
print("\nDB llm-stats board dates:", boards)
print("DB models:", cur.execute("SELECT COUNT(*) FROM models").fetchone()[0])
print("DB scored:", cur.execute("SELECT COUNT(*) FROM composite_scores WHERE is_latest=1").fetchone()[0])
