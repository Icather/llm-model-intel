# -*- coding: utf-8 -*-
"""Compare composite scores: live DB vs preview DB (or a backup)."""
import sqlite3
import sys

old_p = sys.argv[1] if len(sys.argv) > 1 else "llm_intel.db"
new_p = sys.argv[2] if len(sys.argv) > 2 else "_preview/20261220/llm_intel.db"

def load(p):
    con = sqlite3.connect(p)
    r = dict(con.execute("select model_id, score from composite_scores").fetchall())
    con.close()
    return r

old = load(old_p)
new = load(new_p)
print("old", len(old), "new", len(new))
ex = [(k, old[k], new.get(k)) for k in old if k in new]
ex.sort(key=lambda x: -abs(x[2] - x[1]))
for k, o, n in ex[:25]:
    print("%-30s %6.2f -> %6.2f  %+.2f" % (k, o, n, n - o))
print("max abs delta", max(abs(n - o) for k, o, n in ex))
print(">3:", [(k, round(n - o, 2)) for k, o, n in ex if abs(n - o) > 3])
print("missing:", [k for k in old if k not in new])


def ranks(scores):
    s = sorted([(v, k) for k, v in scores.items() if v is not None], reverse=True)
    return {k: i for i, (v, k) in enumerate(s, 1)}


ro, rn = ranks(old), ranks(new)
print("\nrank moves:")
for k, o, n in sorted(ex, key=lambda x: ro[x[0]]):
    if ro.get(k) != rn.get(k):
        print("  %-30s #%d -> #%d" % (k, ro[k], rn[k]))
print("\nnew ranking top 20:")
for k, r in sorted(rn.items(), key=lambda x: x[1])[:20]:
    print("  #%-3d %-28s %.2f (%+.2f)" % (r, k, new[k], new[k] - old[k]))
