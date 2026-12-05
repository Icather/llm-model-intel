# -*- coding: utf-8 -*-
"""2026-12-06 prose pass 2: rewrite the sentences whose scalars/rankings changed.

Numbers are taken live from llm_intel.db (board 2026-12-06 + composite recalculated).
"""
import os
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "generate_master.py")
con = sqlite3.connect(os.path.join(HERE, "llm_intel.db"))
rows = con.execute("SELECT model_id, score FROM composite_scores ORDER BY score DESC").fetchall()
RANK = {m: (i + 1, s) for i, (m, s) in enumerate(rows)}

lines = open(SRC, encoding="utf-8").read().split("\n")


def replace_line(prefix, new_line):
    hit = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hit) == 1, (prefix[:60], len(hit))
    lines[hit[0]] = new_line
    print("  line %d <- %s" % (hit[0] + 1, prefix[:40]))


def sub(old, new):
    txt = "\n".join(lines)
    n = txt.count(old)
    assert n == 1, (old[:50], n)
    txt = txt.replace(old, new, 1)
    lines[:] = txt.split("\n")
    print("  sub ok: %s" % old[:40])


# ---------------------------------------------------------------- POS additions
pos_idx = [i for i, l in enumerate(lines) if l.startswith('    "hy4-flash":')]
assert len(pos_idx) == 1
lines.insert(pos_idx[0] + 1, '''    "minimax-m4": "🆕 **全池第 43（43.3）——12-06 新入池**：MiniMax(12-03)，**2.74T 总参 / 66B 激活** MoE、1M 上下文、原生多模态（文/图/视频入、文出）；**¥5 入 / ¥0.3 缓存 / ¥20 出**（海外 $0.8/$0.05/$3.1）；架构关键：**全部 68 层注意力改用 MSA2 稀疏注意力**（每 token KV 容量 −4×、预填充/解码吞吐 +4.48×/+8×），MFlashKV 把 KV 大部分放 SSD 只留热点块；国产芯片落点：昇腾 950DT 单芯片解码 1589 tok/s（100 tok/s/用户），同速吞吐约为 GB300 跑 Kimi K3.1 的 3 倍；llm-stats 12/06 板 **#77**（41.67/41.24/29.65/28.08）；AA 智能指数 **46.7（max 档）**、单任务成本 $1.74。⚠️ **权重仍闭源**（官方称安全评测后数周内开放）。B 站共识（12-04~12-06 四测）：国产最强编程档、几乎媲美 Opus 5.5 但便宜约 5 倍，代价是高档位 token 烧得极凶（$55 套餐 49 分钟用光）→ 适合长构建、不适合深思考硬啃。本行接替 `minimax-m3` 的旗舰位。",''')
lines.insert(pos_idx[0] + 2, '''    "qwen4-35b-a3b": "🆕 **全池第 47（42.0）——12-06 新入池**：阿里(12-04)，**Qwen4 系列首个开源权重**（Apache-2.0）、35B 总参 / 3B 激活（另约 205 亿 n-gram 嵌入 + 20 亿 MTP 参数）、原生 1M 上下文（API 侧 983K）、文/图/视频入；**¥0.4 入 / ¥0.02 缓存 / ¥2.4 出**（Qwen Cloud $0.06/$0.003/$0.36）；**AA 单任务 $0.55 ≈ Qwen3.8-27B 的 1/6**；官方称优于稠密 Qwen3.8-27B、以 1/3 体量接近 Qwen3.8-Flash-Next；llm-stats 12/06 板 **#83**（41.27/38.65/26.68/29.25）；AA 智能指数 24.7（high 档）。**定位＝本地/批量的成本底**（B 站 12-06：6G 显存跑 256K、双 R9700 12 路并发 1293 tok/s、16G Mac mini 可跑），**不当前沿用**。接替 `qwen3.8-27b` 的轻量开源位（后者仍在榜、仍计分）。",''')

# ---------------------------------------------------------------- GLM-5.4 conclusion
replace_line('out.append("- 🆕 **11/25 入列（暂不计分）：GLM-5.4',
             '''out.append("- 🆕 **GLM-5.4（智谱，11/23 发布）：官方 API 12-02 开放、价格转正，但仍「待评级」** —— 智谱首个 **Loop Transformer** 旗舰（750B 基座、中间 28 层共享权重循环两轮 → 106 层等效），1M 上下文 / 128K 输出、**首个带视觉的 GLM 旗舰**，官方定位「泛 Coding：用代码驱动 3D / 视频 / 机械设计」。✅ **11/25 入列；12/02 官方 Model API 正式开放**（文档新增「迁移至 GLM-5.4」专页与「GLM-5.4（New）」模型页，Model Code `glm-5.4`），**官方牌价 ¥8 入 / ¥2 缓存命中 / ¥28 出**（缓存存储限时免费）—— **与 GLM-5.3 同价，不是溢价档**；库内价格行已由火山引擎 Trae 渠道估价（`estimated`）改为官方 `standard`（verified）。🔴 **为什么仍然不给分**：llm-stats 已收录条目（12/06 板 #437）但四维仍为 null；AA 有分（智能指数 **41.68**、max 档、单任务 **$5.08**），但库内 AA 榜停在 2026-09-07 的 v4.2 单一板期，**单条 v5 观测不插入旧板**（版本混杂会造出假离群点）→ 综合分缺席、散点图不画点，AA 分只作选型参考。**能力与成本参照**：AA 41.7 落在 ERNIE 5.5 Flash（31.3）与 Opus 5.5（59.1）之间，属第一梯队中段而非新王；但**单任务 $5.08 已接近 Opus 5.5 的一半（$10.0）**，高档位用满并不便宜。**怎么用**：① 走 GLM Coding Plan（额度为 GLM-5.3 的 1.5 倍）或官方 API；② 强制默认开深度思考、靠 `reasoning_effort` 调档，长任务别一路拉满（B 站 11/24–12/06 共识：短题平庸、长构建反超，长任务 token 可达同类 Flash 档 5 倍、单题思考 1680 秒）；③ 12/02–12/06 新实测已从「跑分」转向「能干什么」——10 分钟像素动画成片、一段提示词出 3D 赛车游戏、国外盲测能压 Claude 系列。**GLM-5.5（约 3T）仍定 12 月，属预告、不落地不入池**。")''')

# ---------------------------------------------------------------- 性价比之王
replace_line('out.append("- **性价比之王**：GLM-5.3-Flash',
             '''out.append("- **性价比之王**：GLM-5.3-Flash — 49.6 分 / ¥2.8，SWE-bench 92.0%，**每元百万 token 能力仍全场最高**；MiniMax M3.1 Flash（49.6 / ¥4）能力**完全打平**（Δ 0.0，CI 大幅重叠）却贵 43% —— 结构没变：**能力并列，每元能力仍差一截**。新入的 **Qwen4-35B-A3B（42.0 / ¥2.4）** 把「绝对低价档」门槛再压低一档：比它便宜 14%，但低 7.6 分 → 是「能跑就行」的选择，不是同档替代。")''')

# ---------------------------------------------------------------- 11/22 入池
replace_line('out.append("- 🆕 **11/22 入池 2 个**',
             '''out.append("- 🆕 **11/22 入池 2 个（12/06 板值已同步）**：**Gemini 4 Neon（61.6，第 3，$3/$15）**、**GPT-6.1 Sol（53.1，第 18，$2/$10）**。Neon 是 Google 4 代的中间档（Hydrogen 日常 / Neon 居中 / Carbon 复杂），**入池即空降第 3**——但它赢在 **Agent（llm-stats 45.37 全库第 2、AA Coding Agent Index 58.6 全站第 1）而非推理**（Reasoning 56.90 与 Opus 5.5 的 56.81 基本持平、高于 Carbon 的 53.34，但不敌 Fable 5.2 的 59.74）；**单任务成本 ¥26.57**（比 Carbon 便宜 43%、比 Opus 5.5 贵 53%）→ 适合 agent 编排 / 长任务，不适合高频批量。GPT-6.1 Sol 是补漏：**09/30 就发布、库内漏了两个半月**，同价下比 GPT-6 Sol（52.7 分档位上 45.59）高 7 分，但仍落后 11/17 的 GPT-6.2 Sol（55.9，第 12）2.8 分 → 新装一律选 6.2 Sol，6.1 Sol 只用于成本已锁定的存量管线。")''')

# ---------------------------------------------------------------- 旗舰平衡档
replace_line('out.append("- **旗舰平衡档**',
             '''out.append("- **旗舰平衡档**：**Qwen4-Max（52.6/¥30）** 与 **Qwen3.8 Max（52.8/¥36）** 几乎同分且前者更便宜（¥30 vs ¥36），但前者是**唯一 2.4T 级闭源新架构**（QSA + 原生视觉）、后者是**唯一 2.4T 级开源权重**（Apache-2.0）→ 自托管/微调只能选 Qwen3.8 Max；GLM-5.3（51.7/¥28）开源干净、Coding 37.63 高于 Qwen4-Max 的 36.92；Hy4 preview（50.5/¥18）是同档最便宜的中文旗舰，11/4 已出正式版 Hy4（同价，权重 11/20 已开源，仍无 llm-stats 分 → 待评级）；**新入的 MiniMax M4（43.3/¥20）不在这一档，它的意义是把 2.7T 级的能力压到 ¥20 输出价**。")''')

# ---------------------------------------------------------------- 天花板
replace_line("out.append('- **能力天花板（全池）**",
             '''out.append('- **能力天花板（全池）**：**Claude Fable 5.2（65.2）稳居第 1**，第 2–4 名挤在 0.7 分内——**Opus 5.5（62.0）、Gemini 4 Neon（61.6）、GPT-6.2 Astra（61.3）**，CI 全部大幅重叠（±8.5），实务上是同一梯队；其后 Mythos 5.2（60.3）、Sonnet 5.5（59.9）、Gemini 4 Carbon（59.6）。**llm-stats 全球前 10 现在只剩 Mythos Preview（无独立价目）还在库外**；新出的 MiniMax M4 在 llm-stats 只到 #77（41.67），**与自家宣传的「前沿」口径有 8 分差距**，别按发布会话术选型。')''')

# ---------------------------------------------------------------- 开源阵营
replace_line("out.append('- **开源阵营（open weights）位置**",
             '''out.append('- **开源阵营（open weights）位置**：**Kimi K3.1 Pro（56.7）全池第 10、开源权重第一**（llm-stats 53.92/52.87/40.63/40.06，榜内 #9），领先次席 **ERNIE 5.5 Flash（53.4，第 17）3.3 分**。🔴 **开源第二把交椅本轮易主**：**DeepSeek V4.1 Flash 由 53.3 退到 52.7（第 20）**，Coding/Agent 双降（38.55→38.33、37.45→36.18），被 **Qwen3.8 Max（52.8）** 反超；其后 Kimi K3（52.1）、GLM-5.3（51.7）、Hy4 preview（50.5）、MiMo-V2.6-Pro（50.0）、GLM-5.3-Flash（49.6）、MiniMax M3.1 Flash（49.6）连成一档。**开源最强与库内最强（Fable 5.2 65.2）差 8.5 分**，但已反超多数闭源前沿（Gemini 4 Hydrogen 47.2、GPT-6 Sol 46.8、Grok 4.7 46.2）。🆕 **本轮开源新增 1 个：Qwen4-35B-A3B（42.0，Apache-2.0，¥2.4）**——它把「1M 上下文 + 多模态 + 可商用」压到百元级月成本。⚠️ **Hy4 权重 11/20 已实际放出**（Tencent Hy License，非 OSI；BF16 约 1.54 TB / FP8 约 770 GB）→ 但 llm-stats 仍无分，留在「待评级」；🔴 **GLM-5.4 权重官方称「计划负责任地开源」但无时间表**（open_weights=0，且无 llm-stats 分）；Qwen4-Max 明确**不开源**。⚠️ **AA 智能指数现行口径仍为 v5，库内 `AA/intelligence_index` 组仍为 v4.2** → 待专项整组替换。')''')

# ---------------------------------------------------------------- 速度/性价比
sub("**DeepSeek V4.1 Flash**（53.3，第 16）", "**DeepSeek V4.1 Flash**（52.7，第 20）")
sub("Overall 49.78 / Coding 38.55 / Agent 37.45", "Overall 48.15 / Coding 38.33 / Agent 36.18")
sub("Coding 与 Agent 均超 V4 Pro 的 36.6 / 33.1", "Coding 与 Agent 均超 V4 Pro 的 36.48 / 32.98")

# ---------------------------------------------------------------- 算法/超长输出
sub("DeepSeek V4 Pro（48.3 分", "DeepSeek V4 Pro（48.5 分")
sub("Flash 在 llm-stats Coding 38.6 / Agent 37.5 反超", "Flash 在 llm-stats Coding 38.3 / Agent 36.2 反超")

# ---------------------------------------------------------------- 端侧
sub("Qwen3.8-27B（43.0 分，8/5 开源 Apache-2.0 稠密 27.8B",
    "Qwen3.8-27B（43.3 分，8/5 开源 Apache-2.0 稠密 27.8B（轻量开源位 12/04 已由 Qwen4-35B-A3B 接替）")

# ---------------------------------------------------------------- M3.1 Flash
sub("**10/21 入池：MiniMax M3.1 Flash（49.2 / ¥4）**", "**10/21 入池：MiniMax M3.1 Flash（49.6 / ¥4）**")
sub("llm-stats 12/06 板 #41（47.27/44.46/36.39/34.61）", "llm-stats 12/06 板 #40（47.27/44.46/36.39/34.61）")

# ---------------------------------------------------------------- Kimi K3.1 Pro
sub("Kimi K3.1 Pro（56.3，全池第 10 / 开源权重第一 / ¥68）",
    "Kimi K3.1 Pro（56.7，全池第 10 / 开源权重第一 / ¥68）")

# ---------------------------------------------------------------- 散点图
sub("按钮可一键展开全部**已评分**模型（51 个；另有 3 个待评级不入图，见上表）",
    "按钮可一键展开全部**已评分**模型（53 个；另有 3 个待评级不入图，见上表）")
sub("⚠️ **GLM-5.4 不在图里**——它既无第三方分也无官方 API 价，只能落在「待评级」脚注；图上智谱线仍由 GLM-5.3 / -Flash 代表。",
    "⚠️ **GLM-5.4 不在图里**——llm-stats 四维仍为 null，AA 分按纪律不并入旧板，只能落在「待评级」脚注；图上智谱线仍由 GLM-5.3 / -Flash 代表。**12/06 起代表集换了两条线**：MiniMax 旗舰由 M3 换成 M4、阿里轻量开源由 Qwen3.8-27B 换成 Qwen4-35B-A3B（条数仍 32）。")

# ---------------------------------------------------------------- 待评级说明
sub("待 llm-stats / vals.ai / AA 覆盖、或经专项评估确认后补入（MiMo-V2.6-Flash 已于 **11/22 接入排名**；**GLM-5.4 于 11/25 入列**：官方 Model API 至 11/29 仍未开放（Coding Plan 通道已全量开放）、llm-stats/AA/vals 三处均无条目 → 只有模型行与第三方渠道价；Hy4 正式版权重 11/20 已放出但 llm-stats 仍无分，Hy4 preview 轻量版无 API 定价 → 二者仍留此列",
    "待 llm-stats / vals.ai / AA 覆盖、或经专项评估确认后补入（MiMo-V2.6-Flash 已于 **11/22 接入排名**；**GLM-5.4**：官方 Model API 已于 **12-02 开放、官方牌价 ¥8/¥2/¥28 已转正**，AA 亦有分（智能指数 41.68），但 llm-stats 四维仍 null，按「单条 AA v5 观测不并入 v4.2 旧板」纪律仍不参与综合分；Hy4 正式版权重 11/20 已放出但 llm-stats 仍无分，Hy4 preview 轻量版无 API 定价 → 三者仍留此列")

open(SRC, "w", encoding="utf-8").write("\n".join(lines))
print("written")
