# -*- coding: utf-8 -*-
import sqlite3

def load(p):
    con = sqlite3.connect(p)
    cur = con.cursor()
    rows = cur.execute("SELECT c.model_id, c.score FROM composite_scores c").fetchall()
    con.close()
    return {r[0]: r[1] for r in rows}

old = load("llm_intel.db.bak_20261216_maint")
new = load("_preview/20261216/llm_intel.db")
print("old:", len(old), "new:", len(new))
ids = sorted(set(old) | set(new))
delta = []
for k in ids:
    o = old.get(k); n = new.get(k)
    delta.append((k, o, n))
delta.sort(key=lambda x: -(x[2] if x[2] is not None else -99))
print("\n=== NEW RANKING (preview) ===")
for i, (k, o, n) in enumerate(delta, 1):
    d = "" if o is None else "%+.2f" % (n - o)
    print("%2d %-30s %6s -> %6s  %s" % (i, k, "NEW" if o is None else "%.2f" % o, "%.2f" % n if n is not None else None, d))

print("\n=== |delta| sorted (existing only) ===")
ex = [(k, o, n, n - o) for k, o, n in delta if o is not None and n is not None]
ex.sort(key=lambda x: -abs(x[3]))
for k, o, n, d in ex[:20]:
    print("%-30s %6.2f -> %6.2f  %+.2f" % (k, o, n, d))
print("max |delta| =", max(abs(d) for _, _, _, d in ex))
print("n>3:", [k for k, o, n, d in ex if abs(d) > 3])

# rank movement
def ranks(scores):
    s = sorted([(v, k) for k, v in scores.items() if v is not None], reverse=True)
    return {k: i for i, (v, k) in enumerate(s, 1)}
r_old = ranks(old); r_new = ranks(new)
print("\n=== rank moves (composite) ===")
for k, o, n in delta:
    if o is None:
        print("NEW %-30s rank %d (%.2f)" % (k, r_new[k], n))
    elif r_old.get(k) != r_new.get(k):
        print("%-30s rank %s -> %s" % (k, r_old.get(k), r_new.get(k)))
