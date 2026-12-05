# -*- coding: utf-8 -*-
"""2026-12-06 prose pass 1 (mechanical):
  * make _sync_rank rewrite EVERY "全池第 N（X）"/"（全池第 N，X）" occurrence in a model's
    text (the old regexes missed the "（**全池第 21，52.0**" form and only replaced the
    first hit per string);
  * swap the stale four-dim llm-stats tuples (2026-11-22 board) for the 2026-12-06 ones;
  * relabel "11/22 板" -> "12/06 板" in the live region only.
Historical mentions inside 方法论与局限 are left untouched.
"""
import json
import re
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "generate_master.py")
s = open(SRC, encoding="utf-8").read()

OLD_BLOCK = '''_POS_RE = _re.compile(r"(全池第\\s*(?:\\*\\*)?\\s*)(\\d+)(\\s*(?:\\*\\*)?\\s*（)([\\d.]+)(）)")
_POS_RE2 = _re.compile(r"(（全池第\\s*)(\\d+)(，)([\\d.]+)(）)")


def _sync_rank(mid, text):
    if mid not in _RANK:
        return text
    rk, sc = _RANK[mid]
    fmt = lambda m: m.group(1) + str(rk) + m.group(3) + ("%.1f" % sc) + m.group(5)
    t, n = _POS_RE.subn(fmt, text, count=1)
    if n:
        return t
    return _POS_RE2.sub(fmt, text, count=1)
'''
NEW_BLOCK = '''_POS_ALL = _re.compile(r"全池第(\\s*(?:\\*\\*)?\\s*)(\\d+)(\\s*(?:\\*\\*)?\\s*[（，])([\\d.]+)")


def _sync_rank(mid, text):
    """Rewrite every self-referencing 全池第 N（X）/（全池第 N，X） in this model's text.

    2026-12-06: the old two-regex/`count=1` version missed the "（**全池第 21，52.0**"
    form and only fixed the first hit, leaving later ones to rot.
    """
    if mid not in _RANK:
        return text
    rk, sc = _RANK[mid]

    def fmt(m):
        return "全池第" + m.group(1) + str(rk) + m.group(3) + ("%.1f" % sc)

    return _POS_ALL.sub(fmt, text)
'''
assert s.count(OLD_BLOCK) == 1, s.count(OLD_BLOCK)
s = s.replace(OLD_BLOCK, NEW_BLOCK, 1)

cut = s.find('out.append("## 方法论与局限")')
live, tail = s[:cut], s[cut:]

tup = json.load(open(os.path.join(HERE, "_tup_20261206.json"), encoding="utf-8"))
oldt, newt = tup["old"], tup["new"]
pat = re.compile(r"(?<![\d.])(\d{2}\.\d{2})/(\d{2}\.\d{2})/(\d{2}\.\d{2})/(\d{2}\.\d{2})(?![\d.])")


def swap(m):
    got = [float(x) for x in m.groups()]
    for mid, v in oldt.items():
        if all(abs(a - b) < 0.006 for a, b in zip(v, got)):
            nv = newt.get(mid)
            if nv:
                return "/".join("%.2f" % x for x in nv)
    return m.group(0)


before = len(pat.findall(live))
live2 = pat.sub(swap, live)
changed = sum(1 for a, b in zip(pat.finditer(live), pat.finditer(live2)) if a.group(0) != b.group(0))
live2 = live2.replace("11/22 板", "12/06 板")
open(SRC, "w", encoding="utf-8").write(live2 + tail)
print("tuples scanned:", before, "swapped:", changed)
print("remaining 11/22 板 in live:", live2.count("11/22 板"))
