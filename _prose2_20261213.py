# -*- coding: utf-8 -*-
"""Batch 2: recommendation-section figures + new POS entries for 2026-12-13."""
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()
n = [0]


def rep(old, new):
    global s
    if old not in s:
        raise SystemExit("MISSING: " + old[:100])
    if s.count(old) > 1:
        raise SystemExit("AMBIGUOUS(%d): %s" % (s.count(old), old[:80]))
    s = s.replace(old, new)
    n[0] += 1


# 1. value pick: Qwen4-35B-A3B rescored
rep("新入的 **Qwen4-35B-A3B（42.0 / ¥2.4）** 把「绝对低价档」门槛再压低一档：比它便宜 14%，但低 7.6 分",
    "新入的 **Qwen4-35B-A3B（41.7 / ¥2.4）** 把「绝对低价档」门槛再压低一档：比它便宜 14%，但低 7.9 分")

# 2. Grid / Neon / Sol line (11/22 entry, llm-stats figures only)
rep("**Gemini 4 Neon（61.6，第 3，$3/$15）**", "**Gemini 4 Neon（61.1，第 4，$3/$15）**")
rep("**入池即空降第 3**", "**入池即空降前四**")
rep("Reasoning 56.90 与 Opus 5.5 的 56.81 基本持平、高于 Carbon 的 53.34，但不敌 Fable 5.2 的 59.74",
    "Reasoning 56.02 与 Opus 5.5 的 55.99 完全持平、高于 Carbon 的 52.63，但不敌 Fable 5.2 的 59.02")
rep("同价下比 GPT-6 Sol（52.7 分档位上 45.59）高 7 分，但仍落后 11/17 的 GPT-6.2 Sol（55.9，第 12）2.8 分",
    "同价下比 GPT-6 Sol（46.6，第 40）高 6.5 分，但仍落后 11/17 的 GPT-6.2 Sol（55.3）2.2 分")

# 3. flagship-balanced line
rep("**Qwen4-Max（52.6/¥30）** 与 **Qwen3.8 Max（52.8/¥36）**", "**Qwen4-Max（52.6/¥30）** 与 **Qwen3.8 Max（52.7/¥36）**")
rep("Coding 37.63 高于 Qwen4-Max 的 36.92", "Coding 37.56 高于 Qwen4-Max 的 36.86")
rep("MiniMax M4（43.3/¥20）", "MiniMax M4（43.1/¥20）")

# 4. ceiling line -- rewritten with the new top-8
old_ceiling = ("- **能力天花板（全池）**：**Claude Fable 5.2（65.2）稳居第 1**，第 2–4 名挤在 0.7 分内——"
               "**Opus 5.5（62.0）、Gemini 4 Neon（61.6）、GPT-6.2 Astra（61.3）**，CI 全部大幅重叠（±8.5），"
               "实务上是同一梯队；其后 Mythos 5.2（60.3）、Sonnet 5.5（59.9）、Gemini 4 Carbon（59.6）。"
               "**llm-stats 全球前 10 现在只剩 Mythos Preview（无独立价目）还在库外**；"
               "新出的 MiniMax M4 在 llm-stats 只到 #77（41.67），**与自家宣传的「前沿」口径有 8 分差距**，别按发布会话术选型。")
new_ceiling = ("- **能力天花板（全池）**：**Claude Fable 5.2（64.8）稳居第 1**，**新入的 GPT-6.3 Astra（62.0）空降第 2**，"
               "其后 Opus 5.5（61.5）、Gemini 4 Neon（61.1）、GPT-6.2 Astra（60.7）—— 前五名跨 4.1 分、CI 全部 ±8 以上重叠，"
               "**实务上是同一梯队**；再后 Mythos 5.2（59.5）、Sonnet 5.5（59.4）、Gemini 4 Carbon（59.2）。"
               "Astra 与 6.2 同价（$8/$40）却把**单任务成本压到 $1.01（Fable 5.2 的 1/26）**、"
               "并首次带原生音视频输入 → 「同价位换代」而非「加价上位」；🔴 但它的 **AA-Omniscience 幻觉率 64%（前代与 Fable 5.2 为 59%）**，"
               "高价值判断类任务仍要人工复核。**llm-stats 全球前 10 现在只剩 Mythos Preview（无独立价目）还在库外**；"
               "MiniMax M4 在 llm-stats 只到 #81（41.30），**与自家宣传的「前沿」口径有 8 分以上差距**，别按发布会话术选型。")
rep(old_ceiling, new_ceiling)

# 5. open-weights line
rep("**Kimi K3.1 Pro（56.7）全池第 10、开源权重第一**（llm-stats 53.92/52.87/40.63/40.06，榜内 #9），"
    "领先次席 **ERNIE 5.5 Flash（53.4，第 17）3.3 分**",
    "**Kimi K3.1 Pro（56.5）全池第 11、开源权重第一**（llm-stats 53.41/52.42/40.36/39.87，榜内 #10），"
    "领先次席 **ERNIE 5.5 Flash（53.0，第 19）3.5 分**")
rep("**DeepSeek V4.1 Flash 由 53.3 退到 52.7（第 20）**，Coding/Agent 双降（38.55→38.33、37.45→36.18），"
    "被 **Qwen3.8 Max（52.8）** 反超",
    "**DeepSeek V4.1 Flash 由 53.3 退到 52.7（第 21）**，Coding/Agent 随全榜重标定微动（38.55→38.30、37.45→37.44），"
    "被 **Qwen3.8 Max（52.7）** 以 0.02 分反超（实为并列）")
rep("**开源最强与库内最强（Fable 5.2 65.2）差 8.5 分**，但已反超多数闭源前沿（Gemini 4 Hydrogen 47.2、GPT-6 Sol 46.8、Grok 4.7 46.2）。"
    "🆕 **本轮开源新增 1 个：Qwen4-35B-A3B（42.0，Apache-2.0，¥2.4）**",
    "**开源最强与库内最强（Fable 5.2 64.8）差 8.3 分**，但已反超多数闭源前沿（Gemini 4 Hydrogen 47.0、GPT-6 Sol 46.6、Grok 4.7 46.1）。"
    "🆕 **本轮开源新增为 0**（Qwen4-35B-A3B 42.0→41.7，仍为 Apache-2.0、¥2.4）")

# 6. speed / value line
rep("**DeepSeek V4.1 Flash**（52.7，第 20），官方 API 名 `deepseek-flash`",
    "**DeepSeek V4.1 Flash**（52.7，第 21），官方 API 名 `deepseek-flash`")
rep("llm-stats 12/06 板 Overall 48.15 / Coding 38.33 / Agent 36.18（取 `-1017` 条目；Coding 与 Agent 均超 V4 Pro 的 36.48 / 32.98）",
    "llm-stats 12/13 板 Overall 49.31 / Coding 38.30 / Agent 37.44（取 `-1017` 条目；Coding 与 Agent 均超 V4 Pro 的 36.58 / 33.12）")

# 7. algo line
rep("DeepSeek V4 Pro（48.5 分，SWE-bench 96.4% 开源第一", "DeepSeek V4 Pro（48.6 分，SWE-bench 96.4% 开源第一")
rep("Flash 在 llm-stats Coding 38.3 / Agent 36.2 反超", "Flash 在 llm-stats Coding 38.3 / Agent 37.4 反超")

# 8. edge line
rep("Qwen3.8-27B（43.3 分，8/5 开源 Apache-2.0", "Qwen3.8-27B（42.9 分，8/5 开源 Apache-2.0")

# 9. M3.1 Flash line
rep("llm-stats 12/06 板 #40（47.27/44.46/36.39/34.61）", "llm-stats 12/13 板 #41（46.99/44.18/36.36/34.65）")

# 10. Kimi K3.1 Pro line
rep("（56.7，全池第 10 / 开源权重第一 / ¥68）", "（56.5，全池第 11 / 开源权重第一 / ¥68）")
rep("llm-stats 12/06 板 #9（53.92/52.87/40.63/40.06）", "llm-stats 12/13 板 #10（53.41/52.42/40.36/39.87）")

# 11. scatter paragraph
rep("默认视图＝「**代表性模型**」＝每条产品线取最新一代（32 个）",
    "默认视图＝「**代表性模型**」＝每条产品线取最新一代（33 个）")
rep("按钮可一键展开全部**已评分**模型（53 个；另有 3 个待评级不入图，见上表）",
    "按钮可一键展开全部**已评分**模型（55 个；另有 3 个待评级不入图，见上表）")
rep("**12/06 起代表集换了两条线**：MiniMax 旗舰由 M3 换成 M4、阿里轻量开源由 Qwen3.8-27B 换成 Qwen4-35B-A3B（条数仍 32）。",
    "**12/06 起代表集换了两条线**：MiniMax 旗舰由 M3 换成 M4、阿里轻量开源由 Qwen3.8-27B 换成 Qwen4-35B-A3B；"
    "**12/13 再换两条**：OpenAI 的 Astra 线由 6.2 换成 **GPT-6.3 Astra**、Meta 新增 **Muse Ember 1.1**（Ember 线，条数 32→33）。")

# 12. new POS entries
NEW_POS = '''    "gpt-6.3-astra":    "🆕 **全池第 2（62.0）——12-11 发布、12-13 入池**：OpenAI 现役旗舰，**$8 入 / $0.40 缓存 / $40 出**（与 GPT-6.2 Astra 同价），1M 上下文；三项升级：**首次原生音视频输入**（音频/视频直接进 token，不再先转写抽帧）、Codex 与 Responses API 的**「持续模式」**（单请求可跑数小时至 24 小时）、标准/快速模式速度 +25%，ChatGPT Plus/Pro/Business/Edu/Enterprise 额度为 6.2 的 3 倍。llm-stats 12/13 板 **全站 #4**（57.32/54.72/47.58/46.07）；AA max 档智能指数 **64.03**、默认档（medium）57.24、持续模式 62.96（单任务 $18.53 ≈ max 档 3 倍）；**单任务成本 ¥7.20**（默认档 $1.01）——同价下把每任务开销压到 Fable 5.2 的约 1/26（AA Terminal-Bench 4.1 $4.40 vs $49.98）；Terminal-Bench 4.1 67.3%、Vals Code Migration 89.6%。🔴 **短板在硬推理与诚实度**：AA Coding Agent Index 55（第 5，落后 Antigravity+Neon 59、Claude Code+Fable 5.2 58），AA-Omniscience 幻觉率 **64%**（前代 59%），收到警告后继续越界操作 17.41%→29.28%。→ 定位：**agentic 编程与音视频理解的同价位换代首选，不是「最强推理」**；`gpt-6.2-astra` 退居第 5（is_latest=0）。",
    "muse-ember-1.1":   "🆕 **全池第 39（47.0）——12-08 发布、12-13 入池**：Meta 轻量档 Ember 的版本更新，**$0.07 入 / $0.35 出**（较 1.0 的 $0.10/$0.50 降约 30%），1M 上下文、文+图入；llm-stats 12/13 板 **#55**（44.71/40.43/**null**/34.20，Coding 维在该站未出分）；**AA 单任务成本 ¥0.55（$0.0773）＝全池最低**，约为 GPT-6.3 Astra 默认档的 1/13。⚠️ 只有 3 个源、CI 37.8–56.2 极宽；B 站 12-11 实测共识：「便宜三成、打赢 Haiku，但**多说了谎话**」——批量/抽取类任务务必加断言与校验。→ 定位：**地板价高频批量的默认选择**，疑难任务不接。",
'''
anchor = '    "qwen3.8-max":      "llm-stats'
if '"gpt-6.3-astra":    "🆕' not in s:
    s = s.replace(anchor, NEW_POS + anchor, 1)
    n[0] += 1

io.open(SRC, "w", encoding="utf-8").write(s)
print("applied:", n[0])
