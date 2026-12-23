# -*- coding: utf-8 -*-
"""Add subscription-basis task cost (sub_*) to task_cost.json for Anthropic/OpenAI/Google."""
import json
import sqlite3

TODAY = "2026-12-23"
sub = json.load(open("subscription_quota.json", encoding="utf-8"))
tc = json.load(open("task_cost.json", encoding="utf-8"))
m = tc["models"]

con = sqlite3.connect("llm_intel.db")
vendor = dict(con.execute("select id, vendor_id from models"))
con.close()

entry = sub["entry_plan"]
vd = sub["vendor_default"]
THREE = {"anthropic", "openai", "google"}
NO_SUB = {"gpt-6.2-cyber"}

n = 0
for mid, t in m.items():
    v = vendor.get(mid)
    if v not in THREE or mid in NO_SUB:
        continue
    e = entry.get(mid)
    if e and e.get("d", 0) > 0:
        d = e["d"]
        src = "sub-measured:%s(d=%.5f,%s)" % (e["plan_id"], d, e.get("confidence"))
        plan = e["plan_id"]
        yi = e["monthly_yi"]
        fee = e["fee_usd"]
    else:
        f = vd[v]
        d = f["d"]
        src = "sub-vendor-avg:%s(d=%.5f)" % (f["plan_id"], d)
        plan = f["plan_id"]
        yi = f.get("monthly_yi")
        fee = None
    if t.get("sub_d"):
        continue
    t["sub_d"] = round(d, 5)
    t["sub_usd"] = round(t["usd"] * d, 5)
    t["sub_cny"] = round(t["cny"] * d, 3)
    t["sub_plan"] = plan
    t["sub_plan_fee_usd"] = fee
    t["sub_monthly_yi"] = yi
    t["sub_src"] = src
    n += 1
    print("%-28s %-9s d=%.5f  api ¥%7.2f -> sub ¥%6.3f/任务  %s" % (mid, v, d, t["cny"], t["sub_cny"], plan))

meta = tc["_meta"]
meta["sub_note"] = (
    "2026-12-23: for Anthropic / OpenAI / Google the x-axis cost is switched to the SUBSCRIPTION basis: "
    "sub_usd = usd * d, where d = monthly plan fee / API-equivalent value of the plan's monthly token allowance "
    "(tokenews.xyz / Real API Pricing points; entry plan = cheapest plan with a measured point for that model; "
    "models without a direct point use the vendor entry-tier flagship sample and are tagged sub-vendor-avg). "
    "Other vendors stay on the measured/estimated API task cost (cny/usd)."
)
json.dump(tc, open("task_cost.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("sub fields added:", n, "of", len(m))
