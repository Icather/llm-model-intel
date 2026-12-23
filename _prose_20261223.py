# -*- coding: utf-8 -*-
"""2026-12-23 prose updates for generate_master.py (part 1: new POS + key numbers)."""
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, "expected %d got %d for: %s" % (count, n, old[:70])
    s = s.replace(old, new)


# ---------------- new POS entries ----------------
if '"claude-opus-5-6":' not in s.split("POS = {")[1].split("\n}\n")[0]:
    anchor = '\n}\n'
    i = s.find("POS = {")
    j = s.find(anchor, i)
    NEW_POS = (
        '    "claude-opus-5-6": "🆕 **全池第 2（63.2）——12-21 发布、12-23 入池**：Anthropic 新一代 Opus，**$4 入 / $0.20 缓存读 / $20 出**（与 Opus 5.5 同价），1M 上下文 / 128K 输出，思考常开、默认 medium（五档 low→max）。**llm-stats 12/23 板空降全站 #1**（59.97/57.44/42.90/44.01）——超过 Fable 5.2（58.25），Opus 线首次登顶；AA v5.1 max **64.82** / xhigh 61.99 / 默认 medium 58.91，单任务 medium $1.62（max $11.56）；官方自报 Terminal-Bench 4.1 73.0%、TB-Science 79.3%、FrontierCode 2.0 57.6%、AutomationBench 63.0%。亮点是视觉/空间推理（3D 建模、密集图表、前端）；⚠️ 仅 4 个源、CI 55–72 宽；生物/网络安全/LLM 预训练等请求会被安全护栏重定向回旧模型（B 站称「一碰研究就降级」）。`claude-opus-5-5` 退居第 4（is_latest=0，仍计分）。",\n'
        '    "gpt-ada": "🆕 **全池第 3（62.1）——12-21 发布、12-23 入池（有分无价，不入散点图）**：OpenAI **Voyager** 计划首个模型，**邀请制**（仅通过审核的企业/研究机构经 Codex/API/合作平台调用），**未公布公开定价、模型 ID、上下文与通用可用日期**；llm-stats 12/23 板 #3（57.77/51.03/**45.85/45.88**）——Coding/Agent 双项均高于 GPT-6.3 Astra（42.15/42.44），Overall 高 2.0；无 AA 模型页。定位硬工程而非通用对话：凭文字规格设计 64 位 RISC-V 核（最高档 90% 达标、平均吞吐 5.0× 参考核，Astra 2.1×）、GPU kernel 优化、机器人控制（BEHAVIOR-1K 60.8% vs 40.4%）。⚠️ 系统卡：网络安全 Critical、生化与 AI 自我改进 High → 故限制访问；买不到，仅作能力上界锚点。",\n'
        '    "claude-sonnet-5-6": "🆕 **全池第 6（59.6）——12-21 发布、12-23 入池**：Anthropic 中档主力，**$2 / $0.20 / $10**（与 Sonnet 5.5 同价），1M / 128K，思考常开默认 medium，**claude.ai Free 档默认模型**；llm-stats 12/23 板 #7（55.60/52.88/40.30/**42.87**）；AA v5.1 max **59.14**、xhigh 57.40、high 54.25、默认 medium 49.07，单任务 medium $0.74 / max $7.89；官方自报 TB 4.1 67.9%、TB-Science 74.9%、BenchCAD 82.0%。⚠️ 官方自述默认档在 Claude Code 里比 Sonnet 5.5 多花约 10% token；B 站 30 轮实测有「贵一倍的 Opus 5.6 没赢」；`claude-sonnet-5-5` 退居第 8（is_latest=0，仍计分）。",\n'
        '    "gpt-6.2-cyber": "🆕 **全池第 14（56.0）——12-21 发布、12-23 入池**：OpenAI 网络安全专用模型（GPT-6.2 Astra 专项后训练），仅 **Daybreak Red** 获批组织可用（不在 ChatGPT）；**$40 入 / $2 缓存读 / $200 出**（≤272K；超 272K 整单 $80/$4/$300），1.05M 上下文 / 128K 输出；llm-stats 12/23 板 #13（52.35/46.59/40.09/39.72）；官方自报 ExploitBench Plus 82.7% 任意代码执行（GPT-6.3 Astra 71.2%、Gemini Titanium 63.5%、Claude Mythos 5.2 36.5%）。⚠️ 领域专用 + 受限访问，单价是同级通用旗舰 5 倍（task_cost 按标准画像估 $94.5，AA 无页），别拿来跟通用模型比性价比。",\n'
        '    "gemini-helium": "🆕 **全池第 20（53.5）——12-18 发布、12-20 入池、12-23 转正排名**：Google 高频/并行子智能体档，接替 Gemini 4 Hydrogen（同价 $1.50/$0.075/$7.50），1M 统一上下文、五档思考（默认 high）；llm-stats 12/23 板首录 #21（50.08/50.35/31.88/37.21）——**Agent 37.21 高于同门 Hydrogen（32.55）**、Coding 31.88 仅中游；AA v5.1 xhigh 55 / 默认 high 50、单任务 high $2.28；B 站 18 场实测：代码三档全线更快更省，但 21 文件办公题 Hydrogen 更省 → 「代码 Yes、办公 No」。",\n'
        '    "muse-glimmer-1-5": "🆕 **全池第 52（42.7）——12-18 发布、12-20 入池、12-23 转正排名**：Meta 29.6B 稠密开源多模态（Apache-2.0，1M 上下文、文/图/视频入；INT4/NVFP4 量化，32GB 可跑 1M）；托管价 $0.30/$0.04/$1.20（DeepInfra/Inworld，Meta 未自营 API）；llm-stats 12/23 板首录 #86（40.46/39.16/23.13/28.05）；AA v5.1 xhigh 31，<40B 开放权重第一；单任务 $0.62（est）。⚠️ B 站：稠密架构吃显存（万元级卡才有意义），5060 Ti 16GB 调参可提速 97% 与 Qwen4 互有胜负。",\n'
    )
    s = s[:j] + "\n" + NEW_POS + s[j:]
    print("POS entries added")

io.open(SRC, "w", encoding="utf-8").write(s)
print("part1 patched OK")
