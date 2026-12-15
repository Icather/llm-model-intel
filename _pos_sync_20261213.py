# -*- coding: utf-8 -*-
"""Resync the llm-stats quadruples inside generate_master.py POS prose to the
2026-12-13 board. Only quads that match the model's own 2026-12-06 values are
rewritten, so comparison figures (other models' numbers) are left alone.
"""
import io
import json
import re
import sqlite3

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()

# old board values (baseline backup taken before today's patch)
old_b = json.load(open("baseline.json.bak_20261213", encoding="utf-8"))
DIMS = ["llm-stats-Overall", "llm-stats-Reasoning", "llm-stats-Coding", "llm-stats-Agent"]
old = {}
for x in old_b["benchmarks"]:
    if x["leaderboard"] in DIMS:
        old.setdefault(x["model_id"], {})[x["leaderboard"]] = x["value"]

con = sqlite3.connect("llm_intel.db")
new = {}
for mid, lb, v in con.execute(
        "SELECT model_id, leaderboard, value FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'"):
    if lb in DIMS:
        new.setdefault(mid, {})[lb] = v

i = s.find("POS = {")
j = s.find("\n}\n", i)
pos = s[i:j]
QUAD = re.compile(r"(\d{2}\.\d{1,2})\s*/\s*(\d{2}\.\d{1,2})\s*/\s*(\d{2}\.\d{1,2})\s*/\s*(\d{2}\.\d{1,2})")

changed = 0
for key in re.findall(r'^\s*"([a-z0-9.\-]+)":', pos, re.M):
    if key not in new or key not in old:
        continue
    o = [old[key][d] for d in DIMS]
    n = [new[key][d] for d in DIMS]
    # locate this key's entry text
    m = re.search(r'^\s*"' + re.escape(key) + r'":\s*"', pos, re.M)
    if not m:
        continue
    start = m.end()
    end = pos.find('",\n', start)
    body = pos[start:end]

    def sub(mm):
        global changed
        vals = [float(g) for g in mm.groups()]
        if all(abs(a - b) <= 0.6 for a, b in zip(vals, o)):
            changed += 1
            return "%.2f/%.2f/%.2f/%.2f" % tuple(n)
        return mm.group(0)

    nb = QUAD.sub(sub, body)
    if nb != body:
        pos = pos[:start] + nb + pos[end:]

pos = pos.replace("12/06 板", "12/13 板").replace("12-06 板", "12-13 板")
s = s[:i] + pos + s[j:]

# tail figures that are pure diffs and must be rewritten by hand are reported below
io.open(SRC, "w", encoding="utf-8").write(s)
print("quads resynced:", changed)
print("remaining 12/06 refs in POS:", pos.count("12/06"), pos.count("12-06"))
