# -*- coding: utf-8 -*-
"""Apply the 2026-12-13 prose edits to generate_master.py (live segment only)."""
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()
reps = []


def rep(old, new):
    global s
    if old not in s:
        raise SystemExit("MISSING: " + old[:90])
    if s.count(old) > 1:
        raise SystemExit("AMBIGUOUS(%d): %s" % (s.count(old), old[:70]))
    s = s.replace(old, new)
    reps.append(old[:50])


# ---- live date stamp + output path ----
rep('> 更新时点：**2026-12-09** ｜', '> 更新时点：**2026-12-13** ｜')
rep('md_path = os.path.join(HERE, "master_table_20261209.md")',
    'md_path = os.path.join(HERE, "master_table_20261213.md")')

# ---- new read-reminder (12/13) ----
NEW_REMIND = (
    "out.append(\"- 🟡 **读表提醒（12/13）**：**本轮触发「新增模型」阈值（2 个入池）→ 推送简报**；"
    "能力分无一超 3（最大 |Δ| = 0.8，Claude Mythos 5.2 60.3→59.5）、14 家标准输出价零变动。"
    "四点要点：① **llm-stats 全榜 TrueSkill 重定标**：三份 cachebuster 中 2 份字节一致（834,895B）、"
    "构建戳 **2026-12-12T20:31:06**，条目 462→**471**，**在库 43 个模型四维全部下移 −0.04~−1.18**"
    "（最大 claude-mythos-5-2 Reasoning 52.77→51.59）→ 按判据整组替换为 2026-12-13 板"
    "（54 个模型：删 208 行 / 插 215 行，benchmarks 354→361，无僵尸行）；"
    "② 🆕 **入池 2 个（境内外同一标准，均有第三方分 + 官方价目）**：**GPT-6.3 Astra**（OpenAI 12-11，"
    "$8/$0.40/$40，llm-stats **#4** 57.32/54.72/47.58/46.07 → 综合 **62.0，全池第 2**，"
    "AA max 64.03 / 默认 57.24、单任务 $1.01）、**Muse Ember 1.1**（Meta 12-08，$0.07/$0.35，"
    "较 1.0 降 30%，llm-stats #55 44.71/40.43/null/34.20 → **47.0，第 39**，"
    "AA max 40.76、单任务 **$0.0773 为库内最低**）；`gpt-6.2-astra` / `muse-ember` 的 is_latest 置 0；"
    "③ **头部座次变了但差距仍在一个 CI 内**：Fable 5.2 仍第 1（64.8），**GPT-6.3 Astra 空降第 2（62.0）**，"
    "Opus 5.5 退到第 3（61.5）、Gemini 4 Neon 第 4（61.1）、GPT-6.2 Astra 第 5（60.7）——"
    "五名之间 4.1 分、CI 全部 ±8 以上重叠，**实务上仍是同一梯队**；"
    "④ **只记档不入池**：Qwen-SVG（12-11 展示，无基准无权重）、腾讯 Hy3D PolyGen 3.0（12-09，3D 拓扑线）、"
    "Gemini Transcribe 1 / Live 1（12-10，语音专线）、小米 MiMiMo（12-09 论文，MiMo-V3 前的基础研究）、"
    "doubao-seed-evolving（火山方舟周迭代模型，无第三方分）、GPT-6.2 Astra Law（领域 SKU 变体）、"
    "Gemini 4 Krypton（仍仅竞技场路由泄露）。\")\n"
)
anchor_rem = "out.append(\"- 🟡 **读表提醒（12/09）**"
if "读表提醒（12/13）" not in s:
    s = s.replace(anchor_rem, NEW_REMIND + anchor_rem, 1)
    reps.append("insert 读表提醒 12/13")

# ---- change-log entry (12/13) appended after the 12/09 entry ----
NEW_LOG = (
    "out.append('- **12/13 变更（日更；窗口 12/09→12/13 共 4 天；「新增模型」阈值触发 → 推送简报）**："
    "① **llm-stats 全榜 TrueSkill 重定标**：三次 cachebuster 中 2 份字节一致（834,895B）、构建戳 **2026-12-12T20:31:06**"
    "（第三份同日 20:31:03 构建、数据同构），条目 **462→471**，**在库 43 个模型四维全部下移**"
    "（−0.04~−1.18，最大 claude-mythos-5-2 Reasoning 52.77→51.59；轻的反例 gemini-3.8-flash Coding/Agent 反升 +0.21/+0.16）"
    "→ 整组替换为 **2026-12-13 板**（54 个模型：删 208 行 / 插 215 行，benchmarks 354→361，无僵尸行）。"
    "② 🆕 **入池 2 个（境内外同一标准）**：**GPT-6.3 Astra**（12-11，$8/$0.40/$40 与 6.2 同价，"
    "原生音视频输入 + Codex/Responses「持续模式」，llm-stats #4 57.32/54.72/47.58/46.07 → **62.0，全池第 2**；"
    "AA max 64.03 / 默认 57.24 / 持续模式 62.96@$18.53，单任务 $1.01；Terminal-Bench 4.1 67.3%、"
    "Vals Code Migration 89.6%；⚠️ AA-Omniscience 幻觉率 64%）、**Muse Ember 1.1**（12-08，$0.07/$0.35，"
    "较 1.0 的 $0.10/$0.50 降约 30%，llm-stats #55 44.71/40.43/null/34.20 → **47.0 第 39**，"
    "AA max 40.76、单任务 $0.0773 **库内最低**）；`gpt-6.2-astra` / `muse-ember` is_latest 置 0，历史行保留。"
    "③ **14 家标准输出价零变动**：OpenAI 6.3 与 6.2 同价（frontierterm 12-12 实读 $8/$40）、"
    "Anthropic Fable 5.2 $8/$40、Opus 5.5 $4/$20、Haiku 5.5 $0.10/$0.50，Google Carbon $4/$20、"
    "Hydrogen $1.50/$7.50、Neon $3/$15，xAI Grok 4.7 $2/$6，Meta Ember 1.0 $0.10/$0.50，"
    "智谱 GLM-5.4 ¥8/¥2/¥28、阿里 Qwen4-Max $1.5/$4.5、MiniMax M4 ¥5/¥0.3/¥20 —— 逐值未动。"
    "④ **只记档不入池**：Qwen-SVG（12-11 展示图像/视频/文本/音频统一为可执行代码，**无基准、无权重、无价目**）、"
    "腾讯 Hy3D PolyGen 3.0（12-09，4K 精度 / 6 万面，3D 拓扑线）、Google Gemini Transcribe 1 / Live 1"
    "（12-10，$1.25/$7.50 每百万音频 token，语音专线）、小米 MiMiMo（12-09 论文，700B 循环层、"
    "DeepSWE 23.0%→44.0%，官方称 MiMo-V3 前仍需基础研究）、doubao-seed-evolving（火山方舟周迭代 Coding/Agent 模型，"
    "¥6/¥30，llm-stats/AA 均无独立条目）、GPT-6.2 Astra Law（OpenAI 领域 SKU，同价、Coding null）、"
    "Gemini 4 Krypton（12-05~12-10 仅竞技场路由泄露）。"
    "⑤ 数据增量：model 56→58、price 124→129（+5，均为两个新模型的 USD/CNY/plan_equiv 行）、"
    "benchmark 354→361、sources 392→399、signals 514→521；`task_cost.json` +2（Astra $1.0136 / Ember 1.1 $0.0773，"
    "均 AA 实测）、`effort_tiers.json` +1（Astra 5 档 low→max；Ember 1.1 AA 只给单档 → 仅入 task_cost）。"
    "⑥ **能力分无一超 3**（最大 |Δ| = 0.8）；**头部 −0.4~−0.8 属全榜重标定，不是能力退步**；"
    "排名变化集中在新模型插入：Astra 空降第 2、Opus 5.5 与 Neon 各退一位。"
    "⑦ vals.ai SWE-bench Verified 仍冻结在 2026-09-01，无增量。')\n"
)
anchor_log = "md_path = os.path.join(HERE, \"master_table_20261213.md\")"
if "**12/13 变更（日更" not in s:
    s = s.replace(anchor_log, NEW_LOG + anchor_log, 1)
    reps.append("insert 变更记录 12/13")

io.open(SRC, "w", encoding="utf-8").write(s)
print("applied:", len(reps))
for r in reps:
    print("  -", r)
