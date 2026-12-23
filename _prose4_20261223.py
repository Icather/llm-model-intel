# -*- coding: utf-8 -*-
"""2026-12-23b: rewrite 选型结论, reminders, changelog and POS sync after the
board expansion + subscription-basis change."""
import io
import re

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()
L = s.split("\n")

# ---------- 1. new 选型结论 block ----------
CONCL = [
    'out.append("- **低价档三强（性价比）**：**MiMo-V2.6-Flash（44.0 分 / ¥2，分/元 22.0）＝每元百万 token 能力全场最高**；**Qwen3.8-Flash-Next（45.3 / ¥2.7）** 与 **GLM-5.3-Flash（43.6 / ¥2.8）** 紧随（分/元 16.8 / 15.6）——三者能力差 ≤2 分、CI 大幅重叠，按来源数与场景挑即可。**Qwen4-35B-A3B（39.5 / ¥2.4）** 更便宜一档，是「能跑就行」的绝对低价位。⚠️ 本轮 9 个新榜偏编码/Agent，GLM-5.3-Flash 49.3→43.6、MiMo-V2.6-Flash 45.1→44.0 属**口径变化**而非能力退步。")',
    'out.append("- 🆕 **GLM-5.4（智谱，11/23 发布）：12-23 起转入排名（48.9，全池第 32）** —— 智谱首个 **Loop Transformer** 旗舰（750B 基座、中间 28 层共享权重循环两轮 → 106 层等效），1M 上下文 / 128K 输出、首个带视觉的 GLM 旗舰；官方牌价 ¥8 入 / ¥2 缓存 / ¥28 出（与 GLM-5.3 同价）。此前只查 llm-stats（四维仍 null）故一直待评级；**12-23 新接入的 AA v5.1 智能指数 + TerminalBench 4.1（44.2）+ Arena Code 1692 + Vals VibeCode 64.1 等 6 榜给出 48.9**，与 Hy4 并列第 32。⚠️ 综合分与 GLM-5.3（49.6）相当，开源权重仍无时间表（open_weights=0）；**GLM-5.5（约 3T）仍属预告、未发布**。")',
    'out.append("- 🆕 **11/22 入池 2 个（12/23 口径）**：**Gemini 4 Neon（61.1，第 6，$3/$15）**、**GPT-6.1 Sol（55.2，第 18，$2/$10）**。Neon 是 Google 4 代的中间档（Hydrogen 日常 / Neon 居中 / Carbon 复杂），强项是 **Agent（llm-stats 41.83 全站第 6）**；Reasoning 54.49 介于 Opus 5.5（55.38）与 Carbon（52.01）之间。**订阅口径单任务成本 ¥1.51**（Google AI Pro，d=5.69%；API 口径 ¥26.57 已不作比较基准）。GPT-6.1 Sol 是补漏：09/30 就发布、库内漏了两个半月，同价下比 GPT-6 Sol（49.4，第 30）高 5.8 分，但仍落后 11/17 的 GPT-6.2 Sol（55.9，第 16）0.7 分 → 新装一律选 6.2 Sol。")',
    'out.append("- **旗舰平衡档**：**Qwen4-Max（51.9/¥30）** 与 **Qwen3.8 Max（49.5/¥36）** 同档且前者更便宜，前者是唯一 2.4T 级闭源新架构（QSA + 原生视觉）、后者是唯一 2.4T 级开源权重（Apache-2.0）→ 自托管/微调只能选 Qwen3.8 Max；GLM-5.3（49.6/¥28）开源干净、Coding 33.90 高于 Qwen4-Max 的 32.74；Hy4（48.9/¥18，权重已开源）12-23 起获 7 个新榜评分转入排名，同价 Hy4 preview 48.2；**MiniMax M4（47.9/¥20）** 把 2.7T 级能力压到 ¥20 输出价。")',
    'out.append("- **能力天花板（全池）**：**Claude Fable 5.2（65.1）稳居第 1**，**GPT-6.3 Astra（63.7）第 2、Claude Opus 5.6（63.0）第 3、Opus 5.5（62.4）第 4、GPT-Ada（62.1）第 5** —— 前五名跨 3.0 分、CI 全部重叠，**实务上是同一梯队**；再后 Gemini 4 Neon（61.1）、Sonnet 5.6（60.1）、Sonnet 5.5（59.9）、Gemini 4 Carbon（59.7）、GPT-6.2 Astra（59.0）。GPT-6.3 Astra 与 6.2 同价（$8/$40），本轮 12 榜覆盖后升到第 2（新榜偏编码/Agent，Astra 在 Arena / TB / Vals 上占优）——**属口径扩容与权重变化，非能力跃升**。⚠️ GPT-6.3 Astra 的 AA-Omniscience 幻觉率 64% 仍偏高；MiniMax M4 在 llm-stats 只到 #89（40.25）。")',
    'out.append("- **开源阵营（open weights）位置**：**Kimi K3.1 Pro（55.8）全池第 17、开源权重第一**（llm-stats 52.25/51.75/36.61/37.47，榜内 #14），其后 **DeepSeek V4.1 Flash（52.5，第 24）**、**GLM-5.3（49.6，第 28）**、**Qwen3.8 Max（49.5，第 29）**、Kimi K3（49.0）、**Hy4（48.9，第 33）**、ERNIE 5.5 Flash（48.6，第 34）、Qwen3.8-Flash-Next（45.3）、Muse Glimmer 1.5（41.8，第 57）。⚠️ **开源最强与库内最强（Fable 5.2 65.1）差 9.3 分**（扩容前 7.6——新榜偏闭源强项）。🆕 **Kimi K3.2 Flash（53.7，第 21）首次获 4 个新榜评分（AA v5.1 42.9、Arena Code 1775.8 等）转入排名**，但 API 与权重仍「未来几周」开放（open_weights=0）；**DeepSeek V4.1 Flash 1214（44.5，第 50）** 经 12 榜合并 36.1→44.5；`deepseek-v4.1-flash`（1017）置 is_latest=0。⚠️ AA 智能指数已换到 **v5.1**（27 个在库模型），旧 v4.2 组删除。")',
    'out.append("- 🆕 **御三家成本一律按订阅口径（12-23 口径变更，取代 11-21 的固定 k 系数）**：**d ＝ 月费 ÷ 该套餐月 token 额度的 API 等值**（月 token 额度＝tokenews / AI Plan Diff 实测推算：Claude Pro $20→Opus 5.6 约 30.5 亿 tok/月、ChatGPT Plus $20→GPT-6.2 Sol 15.2 亿、Google AI Pro $19.99→Gemini 4 Neon 7.1 亿）。**订阅折算输出价**＝挂牌价 × d：Opus 5.6 ¥2.23/M（d=1.57%）、Sonnet 5.6 ¥1.77/M（2.50%）、GPT-6.3 Astra ¥11.83/M（4.17%）、GPT-6.2 Sol ¥4.47/M（6.30%）、Gemini 4 Neon ¥6.06/M（5.69%）；**Fable 5.2 高达 ¥23.85/M（8.40%，额度消耗约 Opus 的 3.6 倍）**。**单任务订阅成本**（AA 实测 × d）：Opus 5.6 ¥0.18、Sonnet 5.6 ¥0.13、GPT-6.3 Astra ¥0.30、Gemini 4 Neon ¥1.51、Fable 5.2 ¥5.41、GPT-6.2 Astra ¥1.72。⚠️ 只对「额度用满」成立，用三成即 3.3 倍；xAI / Meta 无订阅仍按 API 价读。")',
    'out.append("- 🆕 **速度/性价比首选**：**DeepSeek V4.1 Flash**（52.5，全池第 24），官方 API 名 `deepseek-flash`，**MIT 开源权重**。llm-stats 12/23 板 `-1017` 条目 48.28 / 46.14 / 34.63 / 35.15（Coding 与 Agent 均超 V4 Pro 的 33.45 / 30.86）；**10/17 升级至 V4.1-Flash-1017、12/14 再升 V4.1-Flash-1214**（同 ID 换权重、价格不变；1214 综合 44.5 见其定位列）。价格：输出 ¥8（高峰）/¥4（闲时）、输入 ¥2/¥1、缓存命中 ¥0.04/¥0.02。⚠️ **V4 Pro 已是常规在售**，高峰 9.0/0.3/27.0、闲时 4.5/0.15/13.5。")',
    'out.append("- **算法/超长输出**：DeepSeek V4 Pro（46.9 分，SWE-bench 96.4% 开源第一，谷时半价）——维持独立 SKU，但「高端更贵」的定位已被自家 Flash 挤压（Flash 在 llm-stats Coding 34.6 / Agent 35.2 反超，价格仅其 1/3~1/4、并发 5 倍），日常仍建议以 `deepseek-flash` 为默认。")',
    'out.append("- **端侧新选项**：Qwen3.8-27B（39.8 分，8/5 开源 Apache-2.0 稠密 27.8B（轻量开源位 12/04 已由 Qwen4-35B-A3B 接替），原生视觉，国内 ¥12 / 海外 $0.424/$1.696 与 Flash 同价）；Hy4 preview 轻量版（无 API 定价、无榜单锚点，仍待评级、不入评分）。")',
    'out.append("- 🆕 **10/21 入池：MiniMax M3.1 Flash（46.2 / ¥4）**——428B/23B MoE、1M 上下文、文+图+视频输入，**¥1 入 / ¥4 出 / 缓存 ¥0.1，全天恒定**；llm-stats 12/23 板 #46（45.67/43.40/32.88/32.02）。**擅长 Agent 工作流与跨 SaaS 业务流，弱在纯推理与长代码重构**。✅ 权重 10/23 已开源。→ 与 DeepSeek 1017 构成「¥4 档双子」。")',
    'out.append("")',
    'out.append(\'- 🆕 **10/24 入池、11/08 转正排名：Kimi K3.1 Pro（55.8，全池第 17 / 开源权重第一 / ¥68）**——月之暗面 K3.1 系列首款、**K3 的后训练版**：3 万亿级参数、1M 上下文、始终开启思考。**¥13 入 / ¥1.3 缓存命中 / ¥68 出**（海外 $2/$0.20/$10）。✅ 权重已放出（HF；昇腾 0Day 适配）；llm-stats 12/23 板 #14（52.25/51.75/36.61/37.47）。✅ 许可证已核实为 **Kimi K3.1 Pro License**。→ 定位：**用 1/5 于 GPT-6 Astra 的单价买「接近前沿」的长程 Agent 能力**。\')',
    'out.append("")',
    'out.append("- 🔵 **价格分层（11/18 观察，只记档不改分）**：今年国产模型已进入**涨价期**（智谱完成三轮 API 上调、MiniMax 全面翻倍、Kimi K3 系较前代涨超三倍），而**Flash 档反向下探**（Kimi K3.2 Flash 输出 ¥8、Hy4 flash 输出 ¥2、GLM-5.3-Flash ¥2.8、Qwen3.8-Flash-Next ¥2.7、MiMo-V2.6-Flash ¥2）。→ 实务含义：**旗舰档越晚买越贵，Flash 档越晚买越便宜**。")',
    'out.append("- 🔧 **散点图（11/21 改版 + 12/23 订阅口径）**：**永久删除「性价比前沿」（Pareto 金虚线）与「演进连线」**。默认视图＝「**代表性模型**」（每条产品线取最新一代，34 个）；OpenAI 的 Astra / Sol / Terra / Luna 四条线全保留。按钮可一键展开全部**已评分**模型（65 个；另有 1 个待评级（Hy4 轻量版）与 1 个有分无价（GPT-Ada）不入图，见上表）；历史代可按代叠加（空心点）。**12/23 起横轴对 Anthropic / OpenAI / Google 改为「订阅等效单任务成本」**（AA 实测 × d，d 见订阅表），其余厂商仍为 API 口径；混合口径仅示意量级。**12/23 代表集换 4 条线**：Anthropic Opus→**Opus 5.6**、Sonnet→**Sonnet 5.6**、Google Hydrogen→**Gemini Helium**、Meta 新增 **Muse Glimmer 1.5**；**GLM-5.4 / Hy4 / Kimi K3.2 Flash** 现已在图内。")',
    'out.append("")',
]

i0 = next(k for k, l in enumerate(L) if l.startswith('out.append("- **性价比之王**：'))
i1 = next(k for k, l in enumerate(L) if "读表提醒（12/23）" in l)
L = L[:i0] + CONCL + L[i1:]

# ---------- 2. reminder & changelog ----------
REMIND = (
    '- 🟡 **读表提醒（12/23）**：**本轮双阈值触发（新增模型 5 个 + 能力分 |Δ|>3 多个）→ 推送简报**；14 家标准输出价零变动。'
    '**两份口径变更同日落地，看分数先看口径**：① **llm-stats 12-23 板**（485 条，构建戳 2026-12-23T05:57；a 份 474 条为 12-20 旧板已丢）整组替换（61 模型：删 219/插 244）；'
    '② **榜单扩容（12-23b）**：新增 9 个第三方榜（来自 tokenews / Real API Pricing configurations，快照 12-20~12-22）：'
    'AA v5.1 智能指数（27 在库）、AA Coding Agent v2.1（31）、TerminalBench 4.1（42）、AA TerminalBench 4.1（32）、Arena Code WebDev（54）、'
    'Arena Agent Overall（48）、OpenDesign Arena（22）、Vals VibeCode 1.1.1（44）、Vals ProgramBench（32）——替换旧 AA v4.2 与 AA-Coding-Index；'
    '**综合分因此大变**（65 个评分模型）：muse-spark-1-3 −5.8、glm-5.3-flash −5.7、ernie-5.5-flash −3.9、gemini-3-8-flash −3.4、qwen3.8-max −3.0；'
    'deepseek-v4.1-flash-1214 +5.4、gemini-4-hydrogen +4.3、minimax-m4 +3.9、gpt-6.3-astra +3.8、gpt-6.1-terra/gpt-6-sol +3.3 —— 均为**榜单权重变化，不是能力变化**；'
    '③ 🆕 **入池 5 个**：Claude Opus 5.6（63.0 第 3）、Claude Sonnet 5.6（60.1 第 7）、GPT-6.2 Cyber（56.0 第 14）、GPT-Ada（62.1 第 5，有分无价）、Kimi K3.2 Flash（53.7 第 21，4 个新榜转正）；'
    '**GLM-5.4（48.9 第 32，6 榜）与 Hy4（48.9 第 33，7 榜）同由待评级转入排名**；待评级仅剩 Hy4 preview 轻量版；'
    '④ **御三家改订阅口径**：d＝月费÷月 token 额度 API 等值（tokenews/AI Plan Diff 实测）；plan_equiv 27 个模型按 d 重算；主表价格列御三家显示订阅月费（¥142/月 等）；'
    '⑤ 只记档：Hy4.1 flash 公测、Hy World 3、Qwen-Image-Layered、Muse Network、Gemini Titanium、GPT-6.3 Astra Law；Grok 4.8 未发；百度文心 5.0 正式版为 1 月旧闻。'
)
CHANGELOG = (
    '- **12/23 变更（日更 + 口径升级；窗口 12/20→12/23；双阈值触发 → 推送简报）**：'
    '① **llm-stats 12-23 板**（485 条；a 份 474 条与 12-20 板相同丢弃；b/c 两份逐字段一致，构建戳 2026-12-23T05:57）整组替换，61 模型删 219/插 244 行；'
    '② **榜单扩容（9 个新榜，tokenews / Real API Pricing configurations）**：AA-v5.1-Intelligence（27 在库，is_overall=1，替换旧 AA v4.2 21 条）、'
    'AA-v2.1-CodingAgent（31，替换 AA-Coding-Index 11 条）、TerminalBench-4.1（42）、AA-TerminalBench-4.1（32）、Arena-Code-WebDev（54）、Arena-Agent-Overall（48）、'
    'OpenDesign-Arena（22）、Vals-VibeCode-1.1.1（44）、Vals-ProgramBench（32），共 +333 行；每模型取最高分档（max over configurations），board_date 取各榜 snapshot。'
    'benchmarks 390→691。**综合分因此重排**（65 个评分模型 / 仅 1 个待评级）：muse-spark-1-3 53.2→47.4（−5.8）、glm-5.3-flash 49.3→43.6（−5.7）、ernie-5.5-flash 52.5→48.6（−3.9）、'
    'gemini-3-8-flash 48.4→45.0（−3.4）、qwen3.8-max 52.5→49.5（−3.0）、qwen3.8-27b 42.8→39.8（−3.0）；deepseek-v4.1-flash-1214 39.1→44.5（+5.4）、gemini-4-hydrogen 46.8→51.1（+4.3）、'
    'minimax-m4 44.0→47.9（+3.9）、gpt-6.3-astra 59.9→63.7（+3.8）、gpt-6.1-terra 49.0→52.3、gpt-6-sol 46.1→49.4（+3.3）——**口径变化，不是能力变化**。'
    '③ 🆕 **入池 5 个（境内外同一标准）**：claude-opus-5-6（12-21，$4/$0.20/$20，1M/128K，默认 medium；llm-stats #1 59.97/57.44/42.90/44.01，AA v5.1 max 64.82；→ 63.0 第 3；`claude-opus-5-5` is_latest=0）、'
    'claude-sonnet-5-6（$2/$0.20/$10，Free 默认；llm-stats #7；→ 60.1 第 7；`claude-sonnet-5-5` is_latest=0）、gpt-6.2-cyber（$40/$2/$200，Daybreak Red 受限，llm-stats #13；→ 56.0 第 14；无订阅、task_cost 估 $94.5）、'
    'gpt-ada（Voyager 邀请制，无公开定价；llm-stats #3；→ 62.1 第 5；有分无价不入散点图、无 price/task_cost/effort_tiers）、kimi-k3.2-flash（12-22，¥2/¥0.04/¥8，AA v5.1 42.86；4 个新榜 → 53.7 第 21；API 与权重未开）；'
    'gemini-helium / muse-glimmer-1-5 获 llm-stats 收录转正（56.0 第 15 / 41.8 第 57）；**glm-5.4（48.9 第 32，6 榜）与 hy4（48.9 第 33，7 榜）同由待评级转入排名**，待评级仅剩 hy4-lite。'
    '④ **订阅口径（御三家）**：新增 subscription_quota.json（tokenews 实测的 plan×model 月 token：Claude Pro $20→Opus 5.6 30.46 亿、ChatGPT Plus $20→GPT-6.2 Sol 15.16 亿、Google AI Pro $19.99→Gemini 4 Neon 7.1 亿 …；d 与置信度、样本日）。'
    '**plan_equiv 重算**：27 个模型按 d＝月费÷API等值（Opus 5.6 d=1.57%、Sonnet 5.6 2.50%、GPT-6.3 Astra 4.17%、Gemini 4 Neon 5.69%、Fable 5.2 8.40%）；'
    'task_cost 增 sub_d/sub_usd/sub_cny（散点图横轴御三家改订阅等效单任务成本）；主表价格列御三家改显示订阅月费（¥142/月 等）、新增「订阅套餐与订阅 token 额度」章节；plans 表补 OpenAI/Google 套餐（6→15 行）。'
    '⑤ **14 家标准输出价零变动**（DeepSeek 1214 ¥2/¥0.04/¥8、Kimi K3.1 Pro ¥13/¥68、Google 3.8 Flash $0.75 至 12-31、xAI 仍 grok-4.7）。'
    '⑥ 只记档：腾讯 Hy4.1 flash 公测、Hy World 3、阿里 Qwen-Image-Layered、Meta Muse Network、Google Gemini Titanium、GPT-6.3 Astra Law；Grok 4.8 未发；「百度文心 5.0 正式版」为 2026-01 旧闻。'
    '⑦ 数据增量：benchmarks 390→691（+333 新榜 −32 旧 AA）、prices 145（plan_equiv 27 重算）、plans 6→15、sources 429（+18）、signals 558、task_cost 63（27 条加 sub_*）；effort_tiers 26。'
    '⑧ vals.ai SWE-bench Verified 仍冻结 2026-09-01。'
)

out_lines = []
for l in L:
    if "读表提醒（12/23）" in l and l.startswith("out.append("):
        out_lines.append("out.append(" + repr(REMIND) + ")")
    elif "12/23 变更（日更；窗口 12/20→12/23" in l and l.startswith("out.append("):
        out_lines.append("out.append(" + repr(CHANGELOG) + ")")
    else:
        out_lines.append(l)
s = "\n".join(out_lines)

# ---------- 3. POS / misc sync ----------
def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, "expected %d got %d for: %s" % (count, n, old[:90])
    s = s.replace(old, new)

rep("Fable 5.2（58.25）以 63.5 分居首，**新入的 Opus 5.6（59.97）第 2、GPT-Ada（57.77）第 3、GPT-6.3 Astra（55.78）第 5**，本行退居全池第 4（`claude-opus-5-6` 12-21 发布、同价）；",
    "Fable 5.2（58.25）以 65.1 分居首，**GPT-6.3 Astra（55.78）第 2、新入的 Opus 5.6（59.97）第 3、GPT-Ada（57.77）第 5**，本行第 4（`claude-opus-5-6` 12-21 发布、同价）；")
rep("⚠️ 仅 4 个源、CI 52–69 很宽，暂不可当定论", "10 个源、CI 56–69，暂不可当定论")
rep("⚠️ 仅 4 个源、CI 55.0–72.0 很宽；同底座另有 Mythos 5.2（仅核验机构，58.9）。", "12 个源、CI 59–72；同底座另有 Mythos 5.2（仅核验机构，58.9）。")
rep("与 Opus 5.5 的差距 2.4 分，CI 高度重叠——**仍居第一梯队**", "与 Opus 5.5 的差距 3.4 分，CI 高度重叠——**仍居第一梯队**")
rep("比同价的 GPT-6 Sol 高 7.6 分", "比同价的 GPT-6 Sol 高 6.5 分")
rep("**比同价的 GPT-6 Sol（46.1，第 44）高 6.3 分**", "**比同价的 GPT-6 Sol（49.4，第 30）高 5.8 分**")
rep("⚠️ 与 **GPT-6.2 Sol（53.7，第 17）**并存：同价、差 1.3 分，新代更值得选。", "⚠️ 与 **GPT-6.2 Sol（55.9，第 16）**并存：同价、差 0.7 分，新代更值得选。")
rep("（$2/$10，第 44 名 46.1）", "（$2/$10，第 30 名 49.4）")
rep("但**综合能力低 9.6 分**", "但**综合能力低 4.2 分**")
rep("⚠️ 同门 GPT-5.6 Sol 居 #16（55.7）", "⚠️ 同门 GPT-5.6 Sol 居 #22（53.6）")
rep("**综合分（48.1）仍高于 Grok 4.7（45.8）**，差距 2.3", "**综合分（45.7）与 Grok 4.7（45.8）基本持平**")
rep("综合 45.1，**比同门 MiMo-V2.6-Pro（49.3）低 4.2 分**", "综合 44.0，**比同门 MiMo-V2.6-Pro（46.6）低 2.6 分**")
rep("→ 本行现居 **全池第 10**，仍高于 GPT-6.2 Sol；", "→ 本行现居 **全池第 12**，仍高于 GPT-6.2 Sol；")
rep("综合 36.1→39.1，但仍明显低于 1017 的 #30（48.28）", "12 榜合并后 36.1→44.5，仍低于 1017 的 #30（48.28）")
rep("⚠️ 仅 4 个源、CI 44.0–61.0 很宽", "8 个源、CI 41–56")

io.open(SRC, "w", encoding="utf-8").write(s)
print("prose4 patched OK")
