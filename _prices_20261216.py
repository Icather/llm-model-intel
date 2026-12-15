# -*- coding: utf-8 -*-
import sqlite3, json
con = sqlite3.connect("llm_intel.db")
con.row_factory = sqlite3.Row
cur = con.cursor()
print("=== standard price rows ===")
for r in cur.execute("""SELECT p.model_id, m.vendor_id, p.region, p.currency, p.scenario, p.input_per_m, p.cached_per_m, p.output_per_m, p.source_url, p.captured_at
 FROM prices p JOIN models m ON m.id=p.model_id WHERE p.scenario='standard' ORDER BY m.vendor_id, p.model_id, p.region"""):
    print("%-30s %-10s %-4s %-4s in=%s cache=%s out=%s cap=%s" % (r["model_id"], r["vendor_id"], r["region"], r["currency"], r["input_per_m"], r["cached_per_m"], r["output_per_m"], r["captured_at"]))
print("\n=== non-standard rows ===")
for r in cur.execute("""SELECT p.model_id, p.region, p.currency, p.scenario, p.input_per_m, p.cached_per_m, p.output_per_m, p.source_url FROM prices p WHERE p.scenario!='standard' ORDER BY p.model_id, p.scenario"""):
    print("%-30s %-4s %-4s %-12s in=%s cache=%s out=%s | %s" % (r["model_id"], r["region"], r["currency"], r["scenario"], r["input_per_m"], r["cached_per_m"], r["output_per_m"], (r["source_url"] or "")[:60]))
