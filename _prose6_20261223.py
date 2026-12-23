# -*- coding: utf-8 -*-
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()
i = s.find("POS = {")
j = s.find("\n}\n", i)
pos_block = s[i:j]
if '"kimi-k3.2-flash":' not in pos_block:
    NEW = (
        '    "kimi-k3.2-flash": "🆕 **全池第 21（53.7）——12-22 发布、12-23 入池**：月之暗面首款 Flash；1M 上下文、原生图片+视频输入，**¥2 入 / ¥0.04 缓存读 / ¥8 出**（缓存写 5min ¥2 / 1h ¥4）；'
        '**本轮获 4 个新榜评分转入排名**：AA v5.1 智能指数 42.9、Arena Code WebDev 1775.8、Arena Agent Overall、AA TerminalBench 4.1；llm-stats 未收录；'
        'AA 智能指数 max 42.86（与 K3.1 Pro 持平）、每任务输出 27.7 万 token（K3.1 的 3.4 倍）；⚠️ API 与权重仍「未来几周」开放（open_weights=0、许可待定）；'
        '官方自述话痨 / Max 过度思考 / 偶发越界。→ 定位：给 K3.1 Pro 当并行子 Agent 的便宜手脚。",\n'
        '    "glm-5.4": "🆕 **全池第 32（48.9）——11/23 发布、12-23 由待评级转入排名**：智谱首个 **Loop Transformer** 旗舰（750B 基座、中层循环两轮）、1M / 128K、首个带视觉的 GLM 旗舰；'
        '官方牌价 **¥8 入 / ¥2 缓存 / ¥28 出**（与 GLM-5.3 同价）；**6 个新榜首给分**：AA v5.1 智能指数、TerminalBench 4.1 44.2、Arena Code 1692、Vals VibeCode 64.1 等；llm-stats 四维仍 null；'
        '⚠️ 权重「计划开源」无时间表（open_weights=0）。",\n'
    )
    s = s[:j] + "\n" + NEW + s[j:]
    io.open(SRC, "w", encoding="utf-8").write(s)
    print("POS entries added")

v = "_validate_20261223.py"
t = io.open(v, encoding="utf-8").read()
a = '(three - {"gpt-ada"}) <= pe_models, str(sorted((three - {"gpt-ada"}) - pe_models))'
b = '(three - {"gpt-ada", "gpt-6.2-cyber"}) <= pe_models, str(sorted((three - {"gpt-ada", "gpt-6.2-cyber"}) - pe_models))'
assert t.count(a) == 1
t = t.replace(a, b)
io.open(v, "w", encoding="utf-8").write(t)
print("validator patched")
