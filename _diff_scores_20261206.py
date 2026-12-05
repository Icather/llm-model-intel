# -*- coding: utf-8 -*-
"""Diff preview composite vs live DB composite (product vs product)."""
import sqlite3
import sys

LIVE = sys.argv[1] if len(sys.argv) > 1 else "llm_intel.db"
PREV = sys.argv[2] if len(sys.argv) > 2 else "_preview/20261206/llm_intel.db"

def load(p):
    con = sqlite3.connect(p)
    con.row_factory = sqlite3.Row
    rows = con.execute("""SELECT c.model_id, c.score, c.ci_low, c.ci_high, c.n_sources, m.name
                          FROM composite_scores c LEFT JOIN models m ON m.id=c.model_id
                          ORDER BY c.score DESC""").fetchall()
    return {r["model_id"]: r for r in rows}

a, b = load(PREV), load(LIVE)
print("preview models:", len(a), " live models:", len(b))
print("\n%-30s %7s %7s %8s" % ("model", "live", "prev", "delta"))
print("-" * 60)
deltas = []
for mid, r in a.items():
    old = b.get(mid)
    d = r["score"] - old["score"] if old else None
    deltas.append((mid, old["score"] if old else None, r["score"], d))
for mid, o, n, d in sorted(deltas, key=lambda x: (x[3] is None, -(x[3] or 0))):
    print("%-30s %7s %7s %8s %s" % (mid[:30], "new" if o is None else "%.1f" % o, "%.1f" % n,
                                    "-" if d is None else "%+.1f" % d,
                                    "**>3**" if d is not None and abs(d) > 3 else ""))
gone = [m for m in b if m not in a]
print("\nmissing from preview:", gone)
big = [(m, d) for m, o, n, d in deltas if d is not None and abs(d) > 3]
print("\n>3 changes:", big)
print("max |delta|:", max(abs(d) for m, o, n, d in deltas if d is not None))
