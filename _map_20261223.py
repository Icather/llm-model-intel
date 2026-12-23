# -*- coding: utf-8 -*-
import json, sqlite3

rows = json.load(open('_ls_parsed_20261223_b.json', encoding='utf-8'))
by_id = {r['model_id']: r for r in rows}
name_to_id = {}
for r in rows:
    name_to_id.setdefault(r['name'].strip().lower(), r['model_id'])

ALIAS = {
    "deepseek-v4.1-flash": "deepseek-v4.1-flash-1017",
    "deepseek-v4-pro": "deepseek-v4-pro-0813",
    "deepseek-v4-flash": "deepseek-v4-flash-0731",
    "deepseek-v4-flash-vision-exp": "deepseek-v4-flash-vision-exp",
    "doubao-2.1-pro": "seed-2.1-pro",
    "ernie-5.5-flash": "ernie-5.5-flash-preview",
    "hy3": "hy3", "hy4": "hy4", "hy4-flash": "hy4-flash", "hy4-lite": "hy4-lite",
    "muse-glimmer-1-5": "muse-glimmer-1.5-30b",
}
c = sqlite3.connect('llm_intel.db')
dbs = c.execute("select id,name from models").fetchall()
un = []
for mid, nm in dbs:
    cand = None
    if mid in ALIAS and ALIAS[mid] in by_id:
        cand = ALIAS[mid]
    elif mid in by_id:
        cand = mid
    elif (nm or '').strip().lower() in name_to_id:
        cand = name_to_id[(nm or '').strip().lower()]
    if cand is None:
        un.append((mid, nm))
    else:
        r = by_id[cand]
        if cand != mid:
            print("MATCH %-28s -> %-32s O=%s R=%s C=%s A=%s" % (mid, cand, r.get('index_general'), r.get('index_reasoning'), r.get('index_code'), r.get('index_agents')))
print("unmatched:", un)
print("Existing ls board dates in DB:", c.execute("select board_date,count(*) from benchmarks where leaderboard like 'llm-stats-%' group by 1").fetchall())
lsm = [r[0] for r in c.execute("select distinct model_id from benchmarks where leaderboard like 'llm-stats-%'")]
print("ls models:", len(lsm))
for m in sorted(set(x[0] for x in dbs) - set(lsm)):
    print("  no ls:", m)
