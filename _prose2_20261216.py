# -*- coding: utf-8 -*-
"""2026-12-16 prose pass 2: fix residual single-value/claims caught by sweep & manual read."""
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, "expected %d got %d for: %s" % (count, n, old[:70])
    s = s.replace(old, new)


rep("Fable 5.2（59.92）以 64.8 分居首，**GPT-6.3 Astra（57.32）空降第 2、Gemini 4 Neon（57.46）第 4、GPT-6.2 Astra 第 5**",
    "Fable 5.2（59.90）以 64.7 分居首，**GPT-6.3 Astra（57.31）空降第 2、Gemini 4 Neon（57.44）第 4、GPT-6.2 Astra 第 5**")
rep("**GPT-6.2 Sol（55.3，第 14）**并存：同价、差 2.2 分", "**GPT-6.2 Sol（55.4，第 14）**并存：同价、差 2.1 分")
rep("llm-stats 12/16 板 #15（51.81/48.70/37.18/35.90）", "llm-stats 12/16 板 #14（51.81/48.70/37.18/35.90）")
rep("但**综合能力低 9.5 分**", "但**综合能力低 9.2 分**")
rep("同门 GPT-5.6 Sol 居 #7（56.9）", "同门 GPT-5.6 Sol 居 #12（56.2）")
rep("**Agent 37.7 高于 Qwen3.8 Max（34.2）与 GLM-5.3（35.2），Coding 36.8 略低于 GLM-5.3 的 37.6 但高于 Qwen3.8 Max 的 35.8**",
    "**Agent 37.57 高于 Qwen3.8 Max（34.20）与 GLM-5.3（35.17），Coding 36.63 略低于 GLM-5.3 的 37.55 但高于 Qwen3.8 Max 的 35.77**")
rep("**Agent 37.6 反超 GLM-5.3（35.2）与 Qwen3.8 Max（34.2）**，Coding 36.9 与 GLM-5.3（37.6）接近",
    "**Agent 37.54 反超 GLM-5.3（35.17）与 Qwen3.8 Max（34.20）**，Coding 36.86 与 GLM-5.3（37.55）接近")
rep("Coding 34.7 亦高于 GPT-6 Sol（31.5）", "Coding 34.64 亦高于 GPT-6 Sol（31.49）")
rep("Reasoning 46.0 反超自家 GPT-6 Sol（42.0）", "Reasoning 45.96 反超自家 GPT-6 Sol（42.01）")
rep("**综合分（48.2）仍高于 Grok 4.7（46.1）**，差距收窄至 **2.1**", "**综合分（48.5）仍高于 Grok 4.7（46.4）**，差距收窄至 **2.1**")
rep("→ 接入后综合 45.5，**比同门 MiMo-V2.6-Pro（50.0）低 4.5 分**，差距主要在 Coding（32.0 vs 36.7）",
    "→ 接入后综合 45.9，**比同门 MiMo-V2.6-Pro（50.3）低 4.4 分**，差距主要在 Coding（32.0 vs 36.7）")
rep("综合因此只到 35.8", "综合因此只到 35.7")
rep("llm-stats 12/16 板 **全站 #5**（56.65/54.52/45.49/44.06），**Coding 47.4 为全站最高档之一**",
    "llm-stats 12/16 板 **全站 #6**（56.65/54.52/45.49/44.06），**Coding 45.49 属全站第一梯队**")
rep("与 Opus 5.5 的差距仅 0.2 分且 CI 高度重叠——**这是库内第一次有模型在能力上真正逼平 Opus**",
    "与 Opus 5.5 的差距 0.7 分且 CI 高度重叠——**稳居第一梯队**")
rep("llm-stats 12/16 板 **#10**（52.59/48.59/41.03/39.52），比同价的 GPT-6 Sol 高 8.7 分",
    "llm-stats 12/16 板 **#12**（52.59/48.59/41.03/39.52），比同价的 GPT-6 Sol 高 8.4 分")
rep("llm-stats Agent 45.1（全库第 2，仅次于 Fable 5.2 的 46.8）", "llm-stats Agent 45.05（全库第 2，仅次于 Fable 5.2 的 46.75）")
rep("→ 本行退居 **库内第 3**，仍高于 GPT-6.2 Sol", "→ 本行现居 **全池第 10**，仍高于 GPT-6.2 Sol")
rep("（12/16 板 #8）", "（12/16 板 #9）")
rep("**GPT-6 Sol**（$2/$10，第 40 名 46.6）", "**GPT-6 Sol**（$2/$10，第 40 名 47.0）")

io.open(SRC, "w", encoding="utf-8").write(s)
print("pass2 ok")
