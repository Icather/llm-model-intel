# -*- coding: utf-8 -*-
"""Diagnostic: find stale composite numbers in live prose of generate_master.py."""
import io
import re
import sqlite3

s = io.open("generate_master.py", encoding="utf-8").read()
i = s.find("POS = {")
k = s.find("## 方法论与局限")
live = s[i:k]


def load(p):
    con = sqlite3.connect(p)
    d = {r[0]: r[1] for r in con.execute("select model_id, score from composite_scores")}
    con.close()
    return d


old = load("llm_intel.db.bak_20261220_maint")
new = load("llm_intel.db")
# map old rounded 1dp -> new rounded 1dp (skip groups whose new values differ)
from collections import defaultdict
oc2n = defaultdict(set)
for m, v in old.items():
    if m in new:
        oc2n["%.1f" % v].add("%.1f" % new[m])
amb = {k2: v for k2, v in oc2n.items() if len(v) > 1}
print("ambiguous old composite strings:", amb)
for key in sorted(oc2n):
    vals = oc2n[key]
    if len(vals) > 1:
        continue
    nv = next(iter(vals))
    if nv == key:
        continue
    for m in re.finditer(r"(?<![0-9.])" + re.escape(key) + r"(?![0-9])", live):
        a = max(0, m.start() - 26)
        b = m.end() + 20
        ctx = live[a:b].replace("\n", " ")
        print("%s -> %s | ...%s..." % (key, nv, ctx))
