# -*- coding: utf-8 -*-
"""2026-12-23 step1: mechanical updates to generate_master.py & gen_scatter.py.

- date stamps -> 2026-12-23 / master_table_20261223.md / scatter_20261223.html
- POS llm-stats quads resynced old(12-20 backup) -> new(preview DB)
- POS "12/20 板" -> "12/23 板"
"""
import io
import json
import re
import sqlite3

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()

old_b = json.load(open("baseline.json.bak_20261223", encoding="utf-8"))
DIMS = ["llm-stats-Overall", "llm-stats-Reasoning", "llm-stats-Coding", "llm-stats-Agent"]
old = {}
for x in old_b["benchmarks"]:
    if x["leaderboard"] in DIMS:
        old.setdefault(x["model_id"], {})[x["leaderboard"]] = x["value"]

con = sqlite3.connect("_preview/20261223/llm_intel.db")
new = {}
for mid, lb, v in con.execute(
        "SELECT model_id, leaderboard, value FROM benchmarks WHERE leaderboard LIKE 'llm-stats-%'"):
    if lb in DIMS:
        new.setdefault(mid, {})[lb] = v
con.close()

i = s.find("POS = {")
j = s.find("\n}\n", i)
pos = s[i:j]
QUAD = re.compile(r"(\d{2}\.\d{1,2})\s*/\s*(\d{2}\.\d{1,2})\s*/\s*(\d{2}\.\d{1,2})\s*/\s*(\d{2}\.\d{1,2})")

changed = 0
for key in re.findall(r'^\s*"([a-z0-9.\-]+)":', pos, re.M):
    if key not in new or key not in old:
        continue
    if not all(d in old[key] and d in new[key] for d in DIMS):
        continue
    o = [old[key][d] for d in DIMS]
    n = [new[key][d] for d in DIMS]
    m = re.search(r'^\s*"' + re.escape(key) + r'":\s*"', pos, re.M)
    if not m:
        continue
    start = m.end()
    end = pos.find('",\n', start)
    body = pos[start:end]

    def sub(mm):
        global changed
        vals = [float(g) for g in mm.groups()]
        if all(abs(a - b) <= 0.45 for a, b in zip(vals, o)):
            changed += 1
            return "/".join("%.2f" % b for b in n)
        return mm.group(0)

    nb = QUAD.sub(sub, body)
    if nb != body:
        pos = pos[:start] + nb + pos[end:]

pos = pos.replace("12/20 板", "12/23 板")
s = s[:i] + pos + s[j:]

s = s.replace("更新时点：**2026-12-20**", "更新时点：**2026-12-23**")
s = s.replace("master_table_20261220.md", "master_table_20261223.md")

io.open(SRC, "w", encoding="utf-8").write(s)
print("quads resynced:", changed)
print("remaining 12/20 in POS:", pos.count("12/20"))

SC = "gen_scatter.py"
t = io.open(SC, encoding="utf-8").read()
t = t.replace("scatter_20261220.html", "scatter_20261223.html")
t = t.replace('DATE = "2026-12-20"', 'DATE = "2026-12-23"')
io.open(SC, "w", encoding="utf-8").write(t)
print("scatter dates patched:", t.count("20261223"), t.count("2026-12-23"))
