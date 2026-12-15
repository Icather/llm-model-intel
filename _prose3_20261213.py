# -*- coding: utf-8 -*-
"""Batch 3: fix the stale figures that _stale_sweep flagged (12/13)."""
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()
cnt = [0]


def rep(old, new):
    global s
    if old not in s:
        raise SystemExit("MISSING: " + old[:110])
    if s.count(old) > 1:
        raise SystemExit("AMBIGUOUS: " + old[:80])
    s = s.replace(old, new)
    cnt[0] += 1


# claude-opus-5-5
rep("**全池第 2（61.6）——但全球第 4**：Anthropic(9/22)，llm-stats 57.22/55.99/47.05/43.32（12/13 板 #4）；"
    "Fable 5.2（60.56）以 65.2 分居首，**Gemini 4 Neon（58.39）第 3、GPT-6.2 Astra 第 4**——",
    "**全池第 3（61.5）——但全球第 5**：Anthropic(9/22)，llm-stats 57.22/55.99/47.05/43.32（12/13 板 **#5**）；"
    "Fable 5.2（59.92）以 64.8 分居首，**GPT-6.3 Astra（57.32）空降第 2、Gemini 4 Neon（57.46）第 4、GPT-6.2 Astra 第 5**——")

# gpt-6.1-sol
rep("**比同价的 GPT-6 Sol（46.8，第 39）高 6.3 分**", "**比同价的 GPT-6 Sol（46.6，第 40）高 6.5 分**")
rep("⚠️ 与 **GPT-6.2 Sol（55.6，第 12）**并存：同价、差 2.9 分", "⚠️ 与 **GPT-6.2 Sol（55.3，第 14）**并存：同价、差 2.2 分")

# ernie-5.5-flash
rep("**Agent 37.9 高于 Qwen3.8 Max（34.3）与 GLM-5.3（35.1），Coding 37.3 略低于 GLM-5.3 的 37.6 但高于 Qwen3.8 Max 的 36.0**",
    "**Agent 37.7 高于 Qwen3.8 Max（34.2）与 GLM-5.3（35.2），Coding 36.8 略低于 GLM-5.3 的 37.6 但高于 Qwen3.8 Max 的 35.8**")

# qwen4-max
rep("**Agent 37.5 反超 GLM-5.3（35.1）与 Qwen3.8 Max（34.3）**", "**Agent 37.6 反超 GLM-5.3（35.2）与 Qwen3.8 Max（34.2）**")

# gpt-6.1-terra
rep("**Reasoning 46.7 反超自家 GPT-6 Sol（42.4），Coding 35.0 亦高于 GPT-6 Sol（31.7）**",
    "**Reasoning 46.0 反超自家 GPT-6 Sol（42.0），Coding 34.7 亦高于 GPT-6 Sol（31.5）**")

# grok-4.6
rep("**综合分（48.2）仍高于 Grok 4.7（46.2）**，差距收窄至 **2.0**", "**综合分（48.2）仍高于 Grok 4.7（46.1）**，差距收窄至 **2.1**")

# mimo-v2.6-flash
rep("→ 接入后综合 45.4，**比同门 MiMo-V2.6-Pro（50.0）低 4.6 分**，差距主要在 Coding（32.0 vs 36.8）",
    "→ 接入后综合 45.5，**比同门 MiMo-V2.6-Pro（50.0）低 4.5 分**，差距主要在 Coding（32.0 vs 36.7）")

# hy4-flash
rep("⚠️ **Coding 23.5 明显偏低**（llm-stats #85，GLM-5.3-Flash 30.1）",
    "⚠️ **Coding 23.8 明显偏低**（llm-stats #94，GLM-5.3-Flash 30.2）")

io.open(SRC, "w", encoding="utf-8").write(s)
print("applied:", cnt[0])
