# -*- coding: utf-8 -*-
"""Compare DB standard USD prices vs llm-stats prices; flag >10% or new/changed."""
import json
import sqlite3

rows = json.load(open("_ls_parsed_20261206.json", encoding="utf-8"))
by = {}
for r in rows:
    by.setdefault(r["name"].strip().lower(), r)

con = sqlite3.connect("llm_intel.db")
con.row_factory = sqlite3.Row
cur = con.cursor()
print("prices columns:", [d[1] for d in cur.execute("PRAGMA table_info(prices)")])

models = cur.execute("SELECT id, name FROM models ORDER BY id").fetchall()
print("\n%-26s %-8s %-8s %-8s %-8s %s" % ("model", "db_in$", "ls_in$", "db_out$", "ls_out$", "flag"))
print("-" * 100)
for m in models:
    r = by.get((m["name"] or "").strip().lower())
    if r is None:
        continue
    # standard usd rows
    p = cur.execute("""SELECT input_per_m, output_per_m, currency, scenario, captured_at
                       FROM prices WHERE model_id=? AND currency='USD'
                       ORDER BY CASE scenario WHEN 'standard' THEN 0 WHEN 'estimated' THEN 1
                                              WHEN 'promo' THEN 2 ELSE 3 END, captured_at DESC""",
                    (m["id"],)).fetchall()
    if not p:
        dbi = dbo = None
        note = "no USD row"
    else:
        s = p[0]
        dbi, dbo = s["input_per_m"], s["output_per_m"]
        note = "%s/%s@%s" % (s["scenario"], s["currency"], s["captured_at"])
    lsi, lso = r.get("input_price"), r.get("output_price")
    flag = ""
    if dbi is not None and lsi is not None and dbi:
        if abs(lsi - dbi) / dbi > 0.10:
            flag += "IN>10%% "
    if dbo is not None and lso is not None and dbo:
        if abs(lso - dbo) / dbo > 0.10:
            flag += "OUT>10%% "
    print("%-26s %-8s %-8s %-8s %-8s %s" % (m["id"][:26], dbi, lsi, dbo, lso, (flag + note).strip()))
