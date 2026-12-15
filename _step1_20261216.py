# -*- coding: utf-8 -*-
"""2026-12-16 step1: mechanical updates to generate_master.py & gen_scatter.py.

- date stamps -> 2026-12-16 / master_table_20261216.md / scatter_20261216.html
- POS llm-stats quads resynced old(12-13 backup) -> new(DB)
- POS "12/13 板" -> "12/16 板"
- add POS entry for deepseek-v4.1-flash-1214
"""
import io
import json
import re
import sqlite3

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()

old_b = json.load(open("baseline.json.bak_20261216", encoding="utf-8"))
DIMS = ["llm-stats-Overall", "llm-stats-Reasoning", "llm-stats-Coding", "llm-stats-Agent"]
old = {}
for x in old_b["benchmarks"]:
    if x["leaderboard"] in DIMS:
        old.setdefault(x["model_id"], {})[x["leaderboard"]] = x["value"]

con = sqlite3.connect("llm_intel.db")
new = {}
newrank = {}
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
        if all(abs(a - b) <= 0.6 for a, b in zip(vals, o)):
            changed += 1
            return "/".join("%.2f" % b for b in n)
        return mm.group(0)

    nb = QUAD.sub(sub, body)
    if nb != body:
        # rebuild pos with replaced body
        pos = pos[:start] + nb + pos[end:]

pos = pos.replace("12/13 板", "12/16 板")

NEW_POS = (
    '🆕 **全池第 55（35.8）——12-14 发布、12-16 入池**：DeepSeek V4.1 Flash 第三次迭代（同 API ID `deepseek-flash` 换权重，'
    '旧名 `deepseek-v4-flash` / `-vision-exp` 路由至本权重）；**英伟达 GPU + 华为昇腾 950DT 联合训练**首次官宣；'
    'MIT 开源权重（HF/ModelScope，763B 级）；**价格未变 ¥2 / ¥0.04 / ¥8**（闲时 ¥1/¥0.02/¥4），1M ctx / 384K 输出 / 图像输入；'
    '新增**并行工具调用（PTC）** + 强化 CUA 电脑操作。官方自报：TB 4.1 61.1（1017 为 38.9）、OSWorld 2.1 83.3、SWE-sweep 13.1；'
    'AA 模型页 max 档 **40.64**、单任务 **$0.8575**（每任务 208k 输出 tokens）；llm-stats 12/16 板首录仅 **#151（32.56/31.76/24.10/23.59）**'
    '——明显低于 1017 的 #25（49.30），综合因此只到 35.8，属口径/覆盖差而非能力退步；B 站实测：「138 题输 GPT-6.3 6 分但每轮快近 3 倍」。'
    '→ 定位：**低价长程 Agent 换代主力，综合分暂被低口径拖住，看实际任务**。'
)
if '"deepseek-v4.1-flash-1214":' not in pos:
    pos = pos.rstrip() + '\n    "deepseek-v4.1-flash-1214": ' + json.dumps(NEW_POS, ensure_ascii=False) + ',\n'
s = s[:i] + pos + s[j:]

s = s.replace("更新时点：**2026-12-13**", "更新时点：**2026-12-16**")
s = s.replace("master_table_20261213.md", "master_table_20261216.md")

io.open(SRC, "w", encoding="utf-8").write(s)
print("quads resynced:", changed)
print("remaining 12/13 in POS:", pos.count("12/13"))

# gen_scatter.py
SC = "gen_scatter.py"
t = io.open(SC, encoding="utf-8").read()
t = t.replace("scatter_20261213.html", "scatter_20261216.html")
t = t.replace('DATE = "2026-12-13"', 'DATE = "2026-12-16"')
io.open(SC, "w", encoding="utf-8").write(t)
print("scatter dates patched:", t.count("20261216"), t.count("2026-12-16"))
