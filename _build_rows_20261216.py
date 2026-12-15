# -*- coding: utf-8 -*-
"""Build llm-stats refresh set for 2026-12-16 board + diff vs DB."""
import json
import sqlite3

TODAY = "2026-12-16"
rows = json.load(open("_ls_parsed_20261216.json", encoding="utf-8"))
rank_of = {r["model_id"]: i for i, r in enumerate(rows, 1)}
by_id = {r["model_id"]: r for r in rows}

ALIAS = {
    "deepseek-v4.1-flash": "deepseek-v4.1-flash-1017",
    "deepseek-v4-pro": "deepseek-v4-pro-0813",
    "deepseek-v4-flash": "deepseek-v4-flash-0731",
    "deepseek-v4-flash-vision-exp": "deepseek-v4-flash-vision-exp",
    "doubao-2.1-pro": "seed-2.1-pro",
    "ernie-5.5-flash": "ernie-5.5-flash-preview",
    "hy3": "hy3",
    "hy4": "hy4",
    "hy4-flash": "hy4-flash",
    "hy4-lite": "hy4-lite",
}
name_to_id = {}
for r in rows:
    name_to_id.setdefault(r["name"].strip().lower(), r["model_id"])

DIMS = [("llm-stats-Overall", "ts_overall", "index_general", 1),
        ("llm-stats-Reasoning", "ts_reasoning", "index_reasoning", 0),
        ("llm-stats-Coding", "ts_coding", "index_code", 0),
        ("llm-stats-Agent", "ts_agent", "index_agents", 0)]

con = sqlite3.connect("llm_intel.db")
cur = con.cursor()
db_models = cur.execute("SELECT id, name FROM models").fetchall()
have_ls = {r[0] for r in cur.execute("SELECT DISTINCT model_id FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'")}

targets = {}
unmatched = []
for mid, nm in db_models:
    cand = None
    if mid in by_id:
        cand = mid
    elif mid in ALIAS and ALIAS[mid] in by_id:
        cand = ALIAS[mid]
    elif (nm or "").strip().lower() in name_to_id:
        cand = name_to_id[(nm or "").strip().lower()]
    if cand is None:
        unmatched.append((mid, nm, mid in have_ls))
    else:
        targets[mid] = cand

print("targets:", len(targets))
print("unmatched:", unmatched)

new_bench = []
changes = []
for mid, lid in sorted(targets.items(), key=lambda kv: rank_of[kv[1]]):
    r = by_id[lid]
    for lb, met, fld, ov in DIMS:
        v = r.get(fld)
        if v is None:
            continue
        old = cur.execute("SELECT value, board_date FROM benchmarks WHERE model_id=? AND leaderboard=?",
                          (mid, lb)).fetchone()
        if old is None or abs(old[0] - v) > 0.004:
            changes.append((mid, lb.split('-')[-1], None if old is None else old[0], v, rank_of[lid]))
        new_bench.append({"model_id": mid, "leaderboard": lb, "metric": met, "value": v,
                          "board_date": TODAY, "confidence": "verified", "is_overall": ov,
                          "rank_in_board": rank_of[lid], "n_in_board": len(rows),
                          "source_url": "https://llm-stats.com/leaderboards/llm-leaderboard"})

print("\n=== CHANGES vs DB (%d) ===" % len(changes))
for c in changes:
    print("  %-30s %-10s %s -> %.2f  (#%d)" % (c[0], c[1], "NEW" if c[2] is None else "%.2f" % c[2], c[3], c[4]))

print("\nrows:", len(new_bench), " models:", len({x["model_id"] for x in new_bench}))
print("skipped models with no ls entry:", [m[0] for m in unmatched if m[2]])
json.dump(new_bench, open("_ls_rows_20261216.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("\n=== ranked order (tracked) ===")
for mid, lid in sorted(targets.items(), key=lambda kv: rank_of[kv[1]]):
    r = by_id[lid]
    print("#%-4d %-32s %-28s %s/%s/%s/%s" % (rank_of[lid], mid, lid, r.get("index_general"), r.get("index_reasoning"), r.get("index_code"), r.get("index_agents")))

print("\n=== NEW candidate detail ===")
for r in rows:
    if r["model_id"] not in {v for v in targets.values()} and r["model_id"] in ("deepseek-v4.1-flash-1214",):
        print(json.dumps(r, ensure_ascii=False))
print("\n=== ALL DeepSeek rows on board ===")
for i, r in enumerate(rows, 1):
    if (r.get("organization") or "").lower() == "deepseek":
        print("#%-4d %-32s %-34s %s/%s/%s/%s rel=%s $%s/$%s lic=%s" % (
            i, r["name"], r["model_id"], r.get("index_general"), r.get("index_reasoning"), r.get("index_code"),
            r.get("index_agents"), r.get("release_date"), r.get("input_price"), r.get("output_price"), r.get("license")))
print("\n=== tracked-vendor rows NOT in DB ===")
dbids = {t for t in targets.values()}
ORG = {"anthropic", "openai", "xai", "google", "meta", "zhipu", "z-ai", "alibaba", "tencent",
       "deepseek", "moonshot", "bytedance", "xiaomi", "baidu", "minimax"}
for i, r in enumerate(rows, 1):
    org = (r.get("organization") or "").strip().lower()
    if org not in ORG:
        continue
    if r["model_id"] in dbids:
        continue
    print("#%-4d %-30s %-30s %-10s %6s %6s %6s %6s rel=%-11s lic=%-12s $%s/$%s" % (
        i, r["name"][:30], r["model_id"][:30], org, r.get("index_general"), r.get("index_reasoning"),
        r.get("index_code"), r.get("index_agents"), r.get("release_date"),
        (r.get("license") or "-")[:12], r.get("input_price"), r.get("output_price")))
