# -*- coding: utf-8 -*-
"""Strip HTML to text and diff two snapshots (price-page sanity check)."""
import re
import sys
import difflib


def textof(path):
    h = open(path, encoding="utf-8", errors="replace").read()
    h = re.sub(r"<script[\s\S]*?</script>", " ", h, flags=re.I)
    h = re.sub(r"<style[\s\S]*?</style>", " ", h, flags=re.I)
    h = re.sub(r"<[^>]+>", "\n", h)
    h = h.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"')
    lines = [re.sub(r"\s+", " ", l).strip() for l in h.split("\n")]
    return [l for l in lines if l]


a, b = sys.argv[1], sys.argv[2]
la, lb = textof(a), textof(b)
print("lines:", len(la), len(lb))
d = [l for l in difflib.unified_diff(la, lb, "old", "new", n=0, lineterm="")]
for l in d[:400]:
    print(l)
print("--- diff lines:", len(d))
