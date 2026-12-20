# -*- coding: utf-8 -*-
"""Diagnostic: find stale llm-stats numbers in live prose of generate_master.py."""
import io
import json
import re
import sqlite3

s = io.open("generate_master.py", encoding="utf-8").read()
i = s.find("POS = {")
j = s.find("\n}\n", i)
k = s.find("## 方法论与局限")
# live region = POS dict + everything after it up to the methodology line
live = s[i:k]

oldb = json.load(open("baseline.json.bak_20261220", encoding="utf-8"))
DIMS = ["llm-stats-Overall", "llm-stats-Reasoning", "llm-stats-Coding", "llm-stats-Agent"]
o = {}
for x in oldb["benchmarks"]:
    if x["leaderboard"] in DIMS:
        o.setdefault(x["model_id"], {})[x["leaderboard"]] = x["value"]
con = sqlite3.connect("llm_intel.db")
n = {}
for mid, lb, v in con.execute("select model_id, leaderboard, value from benchmarks where leaderboard like 'llm-stats-%'"):
    if lb in DIMS:
        n.setdefault(mid, {})[lb] = v
con.close()

mapping = {}
amb = {}
for mid, dims in o.items():
    if mid not in n:
        continue
    for lb, ov in dims.items():
        nv = n[mid].get(lb)
        if nv is None or abs(ov - nv) < 0.004:
            continue
        key = "%.2f" % ov
        val = "%.2f" % nv
        if key in mapping and mapping[key] != val:
            amb.setdefault(key, set()).add(mapping[key])
            amb[key].add(val)
        mapping[key] = val
for k2 in amb:
    mapping.pop(k2, None)
print("mapping", len(mapping), "ambiguous", amb)

for key, val in sorted(mapping.items(), key=lambda kv: -len(kv[0])):
    for m in re.finditer(re.escape(key), live):
        a = max(0, m.start() - 28)
        b = m.end() + 22
        ctx = live[a:b].replace("\n", " ")
        print("%s -> %s | ...%s..." % (key, val, ctx))
