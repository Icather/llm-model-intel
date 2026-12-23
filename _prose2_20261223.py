# -*- coding: utf-8 -*-
"""2026-12-23 prose updates for generate_master.py (part 2: sync existing entries)."""
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, "expected %d got %d for: %s" % (count, n, old[:80])
    s = s.replace(old, new)


# ---------------- POS fixes ----------------
rep("llm-stats Overall 49.4（**全池第 23，52.1**", "llm-stats Overall 48.5（**全池第 28，51.9**")
rep("（榜内 #10）；¥13/¥1.3/¥68（海外 $2/$0.20/$10）", "（榜内 #14）；¥13/¥1.3/¥68（海外 $2/$0.20/$10）")
rep("CI 47.8–64.8 仍宽；许可证条款待核", "CI 47.3–64.4 仍宽；许可证条款（Kimi K3.1 Pro License）已核实")
rep("llm-stats 12/23 板 **全站 #4**（55.78/52.20/42.15/42.44）", "llm-stats 12/23 板 **全站 #6**（55.78/52.20/42.15/42.44）")
rep("`gpt-6.2-astra` 退居第 5（is_latest=0）。", "`gpt-6.2-astra` 退居第 10（is_latest=0）。")
rep("llm-stats 12/23 板 **#55**（44.71/40.43/**null**/34.20，Coding 维在该站未出分）；",
    "llm-stats 12/23 板 **#65**（42.95/39.74/**18.71**/31.23，Coding 维本轮补出 → 综合随之大幅下移，属覆盖度补全）；")
rep("⚠️ 只有 3 个源、CI 37.8–56.2 极宽", "⚠️ 4 个源、CI 35–52 仍宽")
rep("llm-stats #23 综合 52.0 —— 但**Qwen4-Max 未开源权重**", "llm-stats #29 综合 51.9 —— 但**Qwen4-Max 未开源权重**")
rep("（Coding/Agent 均超 V4 Pro 的 33.26/30.90；同站另有旧 `DeepSeek-V4.1-Flash` 47.46/46.21/34.51/33.98 属 9 月权重，不双计）",
    "（Coding/Agent 均超 V4 Pro 的 33.45/30.86；同站另有旧 `DeepSeek-V4.1-Flash` 47.46/46.21/34.51/33.98 属 9 月权重，不双计）")
rep("仅 5 源、CI 45.3–61.3 仍宽", "仅 5 源、CI 45.2–61.2 仍宽")
rep("每元百万 token 能力仍最高（49.6/¥2.8）；MiniMax M3.1 Flash（49.6/¥4）完全打平（Δ 0.0，CI 大幅重叠）但贵 43%",
    "每元百万 token 能力仍最高（49.3/¥2.8）；MiniMax M3.1 Flash（49.1/¥4）能力几乎打平（Δ 0.2，CI 大幅重叠）但贵 43%")
rep("**全池第 9（54.3）——闭源模型里第 8**：百度(11/11)", "**全池第 25（52.5）**：百度(11/11)")
rep("llm-stats 现 **榜内 #21**（49.29/48.12/33.22/35.33）——**Agent 35.48 高于 Qwen3.8 Max（31.78）与 GLM-5.3（32.84），Coding 32.98 略低于 GLM-5.3 的 33.80 但高于 Qwen3.8 Max 的 31.98**",
    "llm-stats 现 **榜内 #26**（49.29/48.12/33.22/35.33）——**Agent 35.33 高于 Qwen3.8 Max（31.68）与 GLM-5.3（32.77），Coding 33.22 略低于 GLM-5.3 的 33.90 但高于 Qwen3.8 Max 的 32.06**")
rep("⚠️ 仅 4 个源、CI 46.9–63.9 很宽", "⚠️ 仅 4 个源、CI 44.0–61.0 很宽")
rep("llm-stats 12/23 板 **全站第 1**（58.25/58.22/45.17/44.31），Agent 44.48 亦为全站最高；",
    "llm-stats 12/23 板 **全站第 2**（58.25/58.22/45.17/44.31），Agent 44.31 居全站第 2（GPT-Ada 45.88 第 1）；")
rep("⚠️ 仅 4 个源、CI 56.4–73.4 很宽；同底座另有 Mythos 5.2（仅核验机构，59.5）。",
    "⚠️ 仅 4 个源、CI 55.0–72.0 很宽；同底座另有 Mythos 5.2（仅核验机构，58.9）。")
rep("Fable 5.2（59.32）以 64.6 分居首，**GPT-6.3 Astra（56.88）第 2、Gemini 4 Neon（56.97）第 3、GPT-6.2 Astra 第 5**——**库里第一次不是靠 Opus 撑门面**；",
    "Fable 5.2（58.25）以 63.5 分居首，**新入的 Opus 5.6（59.97）第 2、GPT-Ada（57.77）第 3、GPT-6.3 Astra（55.78）第 5**，本行退居全池第 4（`claude-opus-5-6` 12-21 发布、同价）；")
rep("⚠️ 仅 4 个源、CI 56–74 很宽，暂不可当定论", "⚠️ 仅 4 个源、CI 52–69 很宽，暂不可当定论")
rep("⚠️ 同门 GPT-5.6 Sol 居 #12（56.2）", "⚠️ 同门 GPT-5.6 Sol 居 #16（55.7）")
rep("（榜内 #89）后，**四维均为 OpenAI 四条线中最低**（Coding 22.7 vs Terra 31.6 / Sol 27.1）",
    "（榜内 #94）后，**四维均为 OpenAI 四条线中最低**（Coding 23.1 vs Terra 31.2 / Sol 27.5）")
rep("→ 接入后综合 45.6，**比同门 MiMo-V2.6-Pro（50.1）低 4.5 分**，差距主要在 Coding（28.1 vs 32.9）",
    "综合 45.1，**比同门 MiMo-V2.6-Pro（49.3）低 4.2 分**，差距主要在 Coding（28.3 vs 32.9）")
rep("（12/23 板 #9）；🔴 已被 11/17 的 **GPT-6.2 Astra** 取代（$8/$0.40/$40，降 20%、缓存输入降 60%，四项 llm-stats 全面更高）",
    "（12/23 板 #12）；🔴 已被 11/17 的 **GPT-6.2 Astra** 取代（$8/$0.40/$40，降 20%、缓存输入降 60%，除 Reasoning 外三项 llm-stats 更高）")
rep("llm-stats 12/23 板 **全站 #6**（54.18/52.37/39.85/40.20），**Coding 42.44 属全站第一梯队**",
    "llm-stats 12/23 板 **全站 #10**（54.18/52.37/39.85/40.20），**Coding 39.85 居全站前列**")
rep("与 Opus 5.5 的差距 0.4 分且 CI 高度重叠——**稳居第一梯队**", "与 Opus 5.5 的差距 2.4 分，CI 高度重叠——**仍居第一梯队**")
rep("llm-stats 12/23 板 **#12**（50.60/47.16/36.21/36.24），比同价的 GPT-6 Sol 高 9.0 分",
    "llm-stats 12/23 板 **#17**（50.60/47.16/36.21/36.24），比同价的 GPT-6 Sol 高 7.6 分")
rep("（$2/$10，第 40 名 47.0）", "（$2/$10，第 44 名 46.1）")
rep("**综合分（48.3）仍高于 Grok 4.7（46.2）**，差距收窄至 **2.1**", "**综合分（48.1）仍高于 Grok 4.7（45.8）**，差距 2.3")
rep("llm-stats Agent 43.13（全库第 3，仅次于 Fable 5.2 的 44.48 与 GPT-6.3 Astra 的 44.14）", "llm-stats Agent 41.83（全站第 6）")
rep("llm-stats 12/23 板 #14（50.49/48.02/33.45/33.20），**比同价的 GPT-6 Sol（46.6，第 40）高 6.6 分**",
    "llm-stats 12/23 板 #19（50.49/48.02/33.45/33.20），**比同价的 GPT-6 Sol（46.1，第 44）高 6.3 分**")
rep("⚠️ 与 **GPT-6.2 Sol（55.6，第 13）**并存：同价、差 2.4 分，新代更值得选。", "⚠️ 与 **GPT-6.2 Sol（53.7，第 17）**并存：同价、差 1.3 分，新代更值得选。")
rep("llm-stats #23（48.37/47.81/32.74/35.10）——**Agent 35.27 反超 GLM-5.3（32.84）与 Qwen3.8 Max（31.78）**，Coding 33.10 与 GLM-5.3（33.80）接近",
    "llm-stats #29（48.37/47.81/32.74/35.10）——**Agent 35.10 反超 GLM-5.3（32.77）与 Qwen3.8 Max（31.68）**，Coding 32.74 与 GLM-5.3（33.90）接近")
rep("（#48），**Reasoning 46.04 反超自家 GPT-6 Sol（42.08），Coding 31.59 亦高于 GPT-6 Sol（27.07）**",
    "（#57），**Reasoning 45.27 反超自家 GPT-6 Sol（41.38），Coding 31.20 亦高于 GPT-6 Sol（27.48）**")
rep("**Coding 19.4 明显偏低**（llm-stats #94，GLM-5.3-Flash 26.1）", "**Coding 19.2 明显偏低**（llm-stats #106，GLM-5.3-Flash 26.3）")
rep("llm-stats 12/23 板 **#80**（40.25/40.55/27.30/27.61）", "llm-stats 12/23 板 **#89**（40.25/40.55/27.30/27.61）")
rep("llm-stats 12/23 板 **#92**（39.07/36.98/22.04/25.82）", "llm-stats 12/23 板 **#104**（39.07/36.98/22.04/25.82）")
rep("llm-stats 12/23 板仅 **#156（31.83/31.36/27.46/29.07）**——明显低于 1017 的 #25（48.79），综合因此只到 36.1，属口径/覆盖差而非能力退步",
    "llm-stats 12/23 板仅 **#165（31.83/31.36/27.46/29.07）**——Coding/Agent 本轮上修 +5.8/+7.0，综合 36.1→39.1，但仍明显低于 1017 的 #30（48.28），属口径/覆盖差而非能力退步")

# ---------------- 选型结论 ----------------
rep("GLM-5.3-Flash — 49.6 分 / ¥2.8", "GLM-5.3-Flash — 49.3 分 / ¥2.8")
rep("MiniMax M3.1 Flash（49.8 / ¥4）能力**几乎打平**（Δ 0.2，CI 大幅重叠）却贵 43%", "MiniMax M3.1 Flash（49.1 / ¥4）能力**几乎打平**（Δ 0.2，CI 大幅重叠）却贵 43%")
rep("新入的 **Qwen4-35B-A3B（41.8 / ¥2.4）** 把「绝对低价档」门槛再压低一档：比它便宜 14%，但低 7.8 分",
    "新入的 **Qwen4-35B-A3B（40.9 / ¥2.4）** 把「绝对低价档」门槛再压低一档：比它便宜 14%，但低 8.4 分")
rep("（12/20 板 #449）", "（12/23 板 #458）")
rep("**Gemini 4 Neon（61.3，第 3，$3/$15）**、**GPT-6.1 Sol（53.2，第 19，$2/$10）**", "**Gemini 4 Neon（59.1，第 7，$3/$15）**、**GPT-6.1 Sol（52.4，第 26，$2/$10）**")
rep("（llm-stats 43.13 全库第 3、", "（llm-stats 41.83 全站第 6、")
rep("（Reasoning 56.07 与 Opus 5.5 的 56.05 基本持平、高于 Carbon 的 52.67，但不敌 Fable 5.2 的 59.07）",
    "（Reasoning 54.49 略低于 Opus 5.5 的 55.38、高于 Carbon 的 52.01，但不敌 Fable 5.2 的 58.22）")
rep("同价下比 GPT-6 Sol（46.6，第 40）高 6.6 分，但仍落后 11/17 的 GPT-6.2 Sol（55.6）2.4 分",
    "同价下比 GPT-6 Sol（46.1，第 44）高 6.3 分，但仍落后 11/17 的 GPT-6.2 Sol（53.7）1.3 分")
rep("**Qwen4-Max（52.7/¥30）** 与 **Qwen3.8 Max（52.8/¥36）**", "**Qwen4-Max（51.9/¥30）** 与 **Qwen3.8 Max（52.5/¥36）**")
rep("GLM-5.3（51.7/¥28）开源干净、Coding 33.80 高于 Qwen4-Max 的 33.10", "GLM-5.3（51.5/¥28）开源干净、Coding 33.90 高于 Qwen4-Max 的 32.74")
rep("Hy4 preview（50.7/¥18）", "Hy4 preview（50.3/¥18）")
rep("**新入的 MiniMax M4（43.6/¥20）不在这一档", "**新入的 MiniMax M4（44.0/¥20）不在这一档")
rep("**Claude Fable 5.2（64.6）稳居第 1**，**GPT-6.3 Astra（62.2）第 2**，其后 Opus 5.5（61.3）、Gemini 4 Neon（61.3）、GPT-6.2 Astra（60.9）—— 前五名跨 3.7 分、CI 全部 ±8 以上重叠，**实务上是同一梯队**；再后 Mythos 5.2（59.7）、Sonnet 5.5（59.3）、Gemini 4 Carbon（59.3）。",
    "**Claude Fable 5.2（63.5）稳居第 1**，**新入的 Claude Opus 5.6（63.2）第 2、GPT-Ada（62.1）第 3**，其后 Opus 5.5（60.6）、GPT-6.3 Astra（59.9）—— 前五名跨 3.6 分、CI 全部 ±8 以上重叠，**实务上是同一梯队**；再后 Sonnet 5.6（59.6）、Gemini 4 Neon（59.1）、Sonnet 5.5（59.0）、Mythos 5.2（58.9）、GPT-6.2 Astra（58.2）、Gemini 4 Carbon（58.0）。")
rep("**llm-stats 全球前 10 现在只剩 Mythos Preview（无独立价目）还在库外**；MiniMax M4 在 llm-stats 只到 #80（40.82）",
    "**llm-stats 全球前 10 现已全部在库**（12/23 板前 10：Opus 5.6 / Fable 5.2 / GPT-Ada / Mythos 5.2 / Opus 5.5 / GPT-6.3 Astra / Sonnet 5.6 / Gemini 4 Neon / Sonnet 5.5 / GPT-6.2 Astra）；MiniMax M4 在 llm-stats 只到 #89（40.25）")
rep("**与自家宣传的「前沿」口径有 8 分以上差距**，别按发布会话术选型。", "**与头部有 15 分以上差距**，别按发布会话术选型。")

# 开源阵营 bullet
rep("**Kimi K3.1 Pro（56.6）全池第 11、开源权重第一**（llm-stats 52.89/52.42/36.73/37.68，榜内 #10），领先其后 **ERNIE 5.5 Flash（53.0，第 20）3.6 分**。**DeepSeek V4.1 Flash（53.7，第 17）反超 Qwen3.8 Max（52.8，第 21）**——DeepSeek 取 llm-stats `-1017` 条目 48.79/46.65/34.55/35.17（Coding/Agent 仍超 V4 Pro 的 33.26/30.90）；其后 Kimi K3（52.2）、GLM-5.3（51.7）、Hy4 preview（50.7）、MiMo-V2.6-Pro（50.1）、GLM-5.3-Flash（49.6）、MiniMax M3.1 Flash（49.8）连成一档。🆕 **12-20 入池 2 个（Gemini Helium / Muse Glimmer 1.5）均因 llm-stats 尚未收录、无综合分而留待评级**；最近一个入池开源模型为 **DeepSeek V4.1 Flash 1214（36.1，第 55）**——llm-stats 12/20 板只给 #156（32.21/31.82/21.69/22.06），与 AA max 档 40.64 的读数差距很大，综合分暂被低口径拖住（见其定位列）；`deepseek-v4.1-flash`（1017）置 is_latest=0。**开源最强与库内最强（Fable 5.2 64.6）差 8.0 分**，但已反超多数闭源前沿（Gemini 4 Hydrogen 47.6、GPT-6 Sol 46.6、Grok 4.7 46.2）。Qwen4-35B-A3B 随全榜重标定微调至 41.8（仍为 Apache-2.0、¥2.4）",
    "**Kimi K3.1 Pro（55.9）全池第 15、开源权重第一**（llm-stats 52.25/51.75/36.61/37.47，榜内 #14），领先其后 **ERNIE 5.5 Flash（52.5，第 25）3.4 分**、**DeepSeek V4.1 Flash（53.2，第 21）2.7 分**——DeepSeek 取 llm-stats `-1017` 条目 48.28/46.14/34.63/35.15（Coding/Agent 仍超 V4 Pro 的 33.45/30.86）；其后 Kimi K3（51.9）、GLM-5.3（51.5）、Hy4 preview（50.3）、MiMo-V2.6-Pro（49.3）、GLM-5.3-Flash（49.3）、MiniMax M3.1 Flash（49.1）连成一档。🆕 **12-23：llm-stats 首录 12-20 入池的 Gemini Helium（53.5，第 20）与 Muse Glimmer 1.5（42.7，第 52）→ 两者转入排名**；尚未获 llm-stats 收录的开源模型为 **DeepSeek V4.1 Flash 1214（39.1，第 60）**——llm-stats 12/23 板给 #165（31.83/31.36/27.46/29.07，Coding/Agent 本轮上修 +5.8/+7.0），综合 36.1→39.1 但仍被低口径拖住（见其定位列）；`deepseek-v4.1-flash`（1017）置 is_latest=0。**开源最强与库内最强（Fable 5.2 63.5）差 7.6 分**，但已反超多数闭源前沿（Gemini 4 Hydrogen 46.8、GPT-6 Sol 46.1、Grok 4.7 45.8）。Qwen4-35B-A3B 随全榜重标定微调至 40.9（仍为 Apache-2.0、¥2.4）")

# 速度/性价比 bullet
rep("**DeepSeek V4.1 Flash**（53.7，全池第 17），官方 API 名 `deepseek-flash`", "**DeepSeek V4.1 Flash**（53.2，全池第 21），官方 API 名 `deepseek-flash`")
rep("llm-stats 12/20 板 `-1017` 条目 48.79 / 46.65 / 34.55 / 35.17（Coding 与 Agent 均超 V4 Pro 的 33.26 / 30.90）",
    "llm-stats 12/23 板 `-1017` 条目 48.28 / 46.14 / 34.63 / 35.15（Coding 与 Agent 均超 V4 Pro 的 33.45 / 30.86）")
rep("（同 ID 换权重、价格不变；1214 综合 36.1 见其定位列）", "（同 ID 换权重、价格不变；1214 综合 39.1 见其定位列）")
# 算法/端侧/MiniMax/Kimi bullets
rep("DeepSeek V4 Pro（48.8 分，SWE-bench 96.4% 开源第一", "DeepSeek V4 Pro（48.5 分，SWE-bench 96.4% 开源第一")
rep("Qwen3.8-27B（43.2 分，8/5 开源 Apache-2.0", "Qwen3.8-27B（42.8 分，8/5 开源 Apache-2.0")
rep("**10/21 入池：MiniMax M3.1 Flash（49.8 / ¥4）**", "**10/21 入池：MiniMax M3.1 Flash（49.1 / ¥4）**")
rep("llm-stats 12/20 板 #41（46.42/44.25/32.68/32.37）", "llm-stats 12/23 板 #46（45.67/43.40/32.88/32.02）")
rep("**10/24 入池、11/08 转正排名：Kimi K3.1 Pro（56.6，全池第 11 / 开源权重第一 / ¥68）**", "**10/24 入池、11/08 转正排名：Kimi K3.1 Pro（55.9，全池第 15 / 开源权重第一 / ¥68）**")
rep("llm-stats 12/20 板 #10（52.89/52.42/36.73/37.68）", "llm-stats 12/23 板 #14（52.25/51.75/36.61/37.47）")

# 境外成本 bullet: add the new models
rep("**Opus 5.5 ¥3.52/M、GPT-6 Astra ¥22.25/M", "**Opus 5.6 / Opus 5.5 ¥3.52/M、GPT-6 Astra ¥22.25/M")

# 待评级 intro
rep("**12-20 新入的 Gemini Helium（12-18，AA v5.1 55/50 已有分但 llm-stats 未收录）与 Muse Glimmer 1.5（12-18，AA 31）亦无 composite** → 现共 5 个留此列）。",
    "**Gemini Helium（llm-stats 12/23 板 #21）与 Muse Glimmer 1.5（#86）已于 12-23 转正排名**；**12-23 新入的 Kimi K3.2 Flash**（12-22，¥2/¥8，AA v5.1 max 42.86，llm-stats 尚未收录）无 composite → 现共 4 个留此列）。")

# 散点图 note
rep("按钮可一键展开全部**已评分**模型（56 个；另有 5 个待评级不入图，见上表）", "按钮可一键展开全部**已评分**模型（62 个；另有 3 个待评级 + 1 个有分无价不入图，见上表）")
rep("每条产品线取最新一代（33 个）", "每条产品线取最新一代（34 个）")
rep("**12/20**：新入 2 个（Gemini Helium / Muse Glimmer 1.5）因 llm-stats 未收录留在待评级、不入图，代表线无更替；DeepSeek Flash 线仍为 1214（综合 36.1）。",
    "**12/20**：新入 2 个（Gemini Helium / Muse Glimmer 1.5）因 llm-stats 未收录留在待评级、不入图，代表线无更替；**12/23**：Anthropic 两条代表线换新——Opus 5.5→**Opus 5.6**、Sonnet 5.5→**Sonnet 5.6**；Google Hydrogen→**Gemini Helium**、Meta 新增 **Muse Glimmer 1.5**（34 个）；新增的 GPT-Ada 有分无价、GPT-6.2 Cyber 为例外档，均不入默认代表集；DeepSeek Flash 线仍为 1214（综合 39.1）。")

io.open(SRC, "w", encoding="utf-8").write(s)
print("prose2 patched OK")
