# -*- coding: utf-8 -*-
"""Scan generate_master.py live region for 4-number tuples and map old board -> new board."""
import json
import re
import sqlite3

SRC = "generate_master.py"
s = open(SRC, encoding="utf-8").read()
cut = s.find('out.append("## 方法论与局限")')
live = s[:cut]

OLD = sqlite3.connect("llm_intel.db.bak_20261206")
NEW = sqlite3.connect("llm_intel.db")
LB = [("llm-stats-Overall", 1), ("llm-stats-Reasoning", 2), ("llm-stats-Coding", 3), ("llm-stats-Agent", 4)]


def tuples(con, board):
    d = {}
    for mid, in con.execute("SELECT DISTINCT model_id FROM benchmarks WHERE leaderboard='llm-stats-Overall'"):
        vals = []
        ok = True
        for lb, _ in LB:
            r = con.execute("SELECT value FROM benchmarks WHERE model_id=? AND leaderboard=? "
                            "ORDER BY board_date DESC LIMIT 1", (mid, lb)).fetchone()
            if r is None:
                ok = False
                break
            vals.append(r[0])
        if ok:
            d[mid] = vals
    return d


oldt = tuples(OLD, "2026-11-22")
newt = tuples(NEW, "2026-12-06")

pat = re.compile(r"(?<![\d.])(\d{2}\.\d{2})/(\d{2}\.\d{2})/(\d{2}\.\d{2})/(\d{2}\.\d{2})(?![\d.])")
hits = []
for m in pat.finditer(live):
    got = [float(x) for x in m.groups()]
    owner = [mid for mid, v in oldt.items() if all(abs(a - b) < 0.006 for a, b in zip(v, got))]
    hits.append((m.start(), m.group(0), owner, newt.get(owner[0]) if owner else None))

print("tuples found:", len(hits))
for st, txt, own, nv in hits:
    ctx = live[max(0, st - 45):st].replace("\n", " ")[-45:]
    print("%-26s %-24s owner=%-22s new=%s  |%s" % (txt, "", own, ["%.2f" % x for x in nv] if nv else "-", ctx))
missing = [h for h in hits if not h[2]]
print("\nunmatched tuples:", len(missing))
for st, txt, own, nv in missing:
    print("   ", txt, "|", live[max(0, st - 60):st + 40].replace("\n", " "))
json.dump({"old": oldt, "new": newt}, open("_tup_20261206.json", "w", encoding="utf-8"))
