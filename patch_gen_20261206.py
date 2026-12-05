# -*- coding: utf-8 -*-
"""2026-12-06: retarget gen_scatter.py (date, output, reps) and generate_master.py (date, output)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GS = os.path.join(HERE, "gen_scatter.py")
GM = os.path.join(HERE, "generate_master.py")


def patch(path, pairs):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = s.count(old)
        assert n == 1, (os.path.basename(path), old[:50], n)
        s = s.replace(old, new, 1)
    open(path, "w", encoding="utf-8").write(s)
    print("patched", os.path.basename(path))


patch(GS, [
    ('scatter_20261202.html', 'scatter_20261206.html'),
    ('DATE = "2026-12-02"', 'DATE = "2026-12-06"'),
    ('"qwen4-max", "qwen3.8-max", "qwen3.8-flash-next", "qwen3.8-27b"',
     '"qwen4-max", "qwen4-35b-a3b", "qwen3.8-max", "qwen3.8-flash-next"'),
    ('"minimax-m3", "minimax-m3.1-flash"', '"minimax-m4", "minimax-m3.1-flash"'),
    ('23 个模型为 AA 实测，14 个为推算', '37 个模型为 AA 实测，16 个为推算'),
])

patch(GM, [
    ('更新时点：**2026-12-02**', '更新时点：**2026-12-06**'),
    ('master_table_20261202.md', 'master_table_20261206.md'),
])
