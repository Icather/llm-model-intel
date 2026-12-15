# -*- coding: utf-8 -*-
import sqlite3, json
con = sqlite3.connect("llm_intel.db")
cur = con.cursor()
rows = cur.execute("""SELECT c.model_id, c.score, m.name, m.vendor_id, m.is_latest FROM composite_scores c
JOIN models m ON m.id=c.model_id ORDER BY c.score DESC""").fetchall()
rows_json = json.load(open("_ls_parsed_20261216.json", encoding="utf-8"))
rank_of = {r["model_id"]: i for i, r in enumerate(rows_json, 1)}
byid = {r["model_id"]: r for r in rows_json}
ALIAS = {"deepseek-v4.1-flash": "deepseek-v4.1-flash-1017", "deepseek-v4-pro": "deepseek-v4-pro-0813",
         "deepseek-v4-flash": "deepseek-v4-flash-0731", "deepseek-v4-flash-vision-exp": "deepseek-v4-flash-vision-exp",
         "doubao-2.1-pro": "seed-2.1-pro", "ernie-5.5-flash": "ernie-5.5-flash-preview", "hy3": "hy3",
         "hy4-preview": "hy4-preview", "gemini-3-8-flash": "gemini-3.8-flash", "muse-spark-1-3": "muse-spark-1.3",
         "muse-ember": "muse-ember-1.0", "gpt-6.3-astra": "gpt-6.3-astra"}
print("%-4s %-30s %-6s %-5s %-8s | %s" % ("#", "id", "score", "ls#", "latest", "ls quad"))
for i, (mid, sc, nm, v, lat) in enumerate(rows, 1):
    lid = ALIAS.get(mid, mid)
    r = byid.get(lid)
    q = ""
    if r:
        q = "%s/%s/%s/%s" % (r.get("index_general"), r.get("index_reasoning"), r.get("index_code"), r.get("index_agents"))
    print("%-4d %-30s %-6.2f %-5s %-8s | %s" % (i, mid, sc, rank_of.get(lid), lat, q))
print("\nTotal composite:", len(rows))
