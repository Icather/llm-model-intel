# -*- coding: utf-8 -*-
"""2026-12-16 prose updates for generate_master.py + gen_scatter.py."""
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, "expected %d got %d for: %s" % (count, n, old[:60])
    s = s.replace(old, new)


# --- 性价比之王
rep("GLM-5.3-Flash — 49.6 分 / ¥2.8", "GLM-5.3-Flash — 49.8 分 / ¥2.8")
rep("MiniMax M3.1 Flash（49.6 / ¥4）能力**完全打平**（Δ 0.0，CI 大幅重叠）",
    "MiniMax M3.1 Flash（49.9 / ¥4）能力**几乎打平**（Δ 0.1，CI 大幅重叠）")
rep("**Qwen4-35B-A3B（41.7 / ¥2.4）** 把「绝对低价档」门槛再压低一档：比它便宜 14%，但低 7.9 分",
    "**Qwen4-35B-A3B（42.2 / ¥2.4）** 把「绝对低价档」门槛再压低一档：比它便宜 14%，但低 7.6 分")

# --- GLM-5.4 pending bullet
rep("（12/06 板 #437）", "（12/16 板 #447）")

# --- 11/22 入池 bullet
rep("**Gemini 4 Neon（61.1，第 4，$3/$15）**", "**Gemini 4 Neon（61.0，第 4，$3/$15）**")
rep("**GPT-6.1 Sol（53.1，第 18，$2/$10）**", "**GPT-6.1 Sol（53.3，第 18，$2/$10）**")
rep("Agent（llm-stats 45.37 全库第 2", "Agent（llm-stats 45.05 全库第 2")
rep("Reasoning 56.02 与 Opus 5.5 的 55.99 完全持平、高于 Carbon 的 52.63，但不敌 Fable 5.2 的 59.02",
    "Reasoning 55.99 与 Opus 5.5 的 55.96 基本持平、高于 Carbon 的 52.60，但不敌 Fable 5.2 的 58.99")
rep("GPT-6 Sol（46.6，第 40）高 6.5 分", "GPT-6 Sol（47.0，第 40）高 6.3 分", count=2)
rep("GPT-6.2 Sol（55.3）2.2 分", "GPT-6.2 Sol（55.4）2.1 分")

# --- 旗舰平衡档
rep("**Qwen4-Max（52.6/¥30）**", "**Qwen4-Max（52.8/¥30）**")
rep("**Qwen3.8 Max（52.7/¥36）**", "**Qwen3.8 Max（52.9/¥36）**")
rep("GLM-5.3（51.7/¥28）开源干净、Coding 37.56 高于 Qwen4-Max 的 36.86",
    "GLM-5.3（51.8/¥28）开源干净、Coding 37.55 高于 Qwen4-Max 的 36.86")
rep("Hy4 preview（50.5/¥18）", "Hy4 preview（50.7/¥18）")
rep("MiniMax M4（43.1/¥20）", "MiniMax M4（43.6/¥20）")

# --- 能力天花板
rep("**Claude Fable 5.2（64.8）稳居第 1**", "**Claude Fable 5.2（64.7）稳居第 1**")
rep("其后 Opus 5.5（61.5）、Gemini 4 Neon（61.1）、GPT-6.2 Astra（60.7）—— 前五名跨 4.1 分",
    "其后 Opus 5.5（61.4）、Gemini 4 Neon（61.0）、GPT-6.2 Astra（60.7）—— 前五名跨 4.0 分")
rep("只到 #81（41.30）", "只到 #81（41.28）")

# --- 开源阵营
rep("（llm-stats 53.41/52.42/40.36/39.87，榜内 #10），领先次席 **ERNIE 5.5 Flash（53.0，第 19）3.5 分**。🔴 **开源第二把交椅本轮易主**：**DeepSeek V4.1 Flash 由 53.3 退到 52.7（第 21）**，Coding/Agent 随全榜重标定微动（38.55→38.30、37.45→37.44），被 **Qwen3.8 Max（52.7）** 以 0.02 分反超（实为并列）；其后 Kimi K3（52.1）、GLM-5.3（51.7）、Hy4 preview（50.5）、MiMo-V2.6-Pro（50.0）、GLM-5.3-Flash（49.6）、MiniMax M3.1 Flash（49.6）连成一档。**开源最强与库内最强（Fable 5.2 64.8）差 8.3 分**，但已反超多数闭源前沿（Gemini 4 Hydrogen 47.0、GPT-6 Sol 46.6、Grok 4.7 46.1）。🆕 **本轮开源新增为 0**（Qwen4-35B-A3B 随全榜重标定微降至 41.7，仍为 Apache-2.0、¥2.4）——它把「1M 上下文 + 多模态 + 可商用」压到百元级月成本。",
    "（llm-stats 53.34/52.33/40.21/39.76，榜内 #10），领先其后 **ERNIE 5.5 Flash（53.1，第 19）3.4 分**。**Qwen3.8 Max 与 DeepSeek V4.1 Flash 并列 52.9（第 20/21）**——DeepSeek 取 llm-stats `-1017` 条目 49.30/46.57/38.30/37.44（Coding/Agent 仍超 V4 Pro 的 36.57/33.12），随全榜重标定四维微动；其后 Kimi K3（52.2）、GLM-5.3（51.8）、Hy4 preview（50.7）、MiMo-V2.6-Pro（50.3）、GLM-5.3-Flash（49.8）、MiniMax M3.1 Flash（49.9）连成一档。🆕 **本轮开源新增 1 个：DeepSeek V4.1 Flash 1214（35.7，第 55）**——llm-stats 12/16 板首录只给 #151（32.56/31.76/24.10/23.59），与 AA max 档 40.64 的读数差距很大，综合分暂被低口径拖住（见其定位列）；`deepseek-v4.1-flash`（1017）置 is_latest=0。**开源最强与库内最强（Fable 5.2 64.7）差 8.2 分**，但已反超多数闭源前沿（Gemini 4 Hydrogen 47.3、GPT-6 Sol 47.0、Grok 4.7 46.4）。Qwen4-35B-A3B 随全榜重标定微升至 42.2（仍为 Apache-2.0、¥2.4）——它把「1M 上下文 + 多模态 + 可商用」压到百元级月成本。")

# --- 速度/性价比首选
rep("**DeepSeek V4.1 Flash**（52.7，第 21），官方 API 名 `deepseek-flash`",
    "**DeepSeek V4.1 Flash**（52.9，与 Qwen3.8 Max 并列第 20/21），官方 API 名 `deepseek-flash`")
rep("llm-stats 12/13 板 Overall 49.31 / Coding 38.30 / Agent 37.44（取 `-1017` 条目；Coding 与 Agent 均超 V4 Pro 的 36.58 / 33.12）",
    "llm-stats 12/16 板 `-1017` 条目 49.30 / 46.57 / 38.30 / 37.44（Coding 与 Agent 均超 V4 Pro 的 36.57 / 33.12）")
rep("**10/17 升级至 V4.1-Flash-1017**（同 ID 换权重），另新增 Search/Fetch",
    "**10/17 升级至 V4.1-Flash-1017、12/14 再升 V4.1-Flash-1214**（同 ID 换权重、价格不变；1214 综合 35.7 见其定位列），另新增 Search/Fetch")

# --- algorithm bullet
rep("DeepSeek V4 Pro（48.6 分，SWE-bench 96.4%", "DeepSeek V4 Pro（48.7 分，SWE-bench 96.4%")

# --- 端侧
rep("Qwen3.8-27B（42.9 分，8/5 开源", "Qwen3.8-27B（43.3 分，8/5 开源")

# --- MiniMax M3.1 Flash bullet
rep("MiniMax M3.1 Flash（49.6 / ¥4）**——428B/23B", "MiniMax M3.1 Flash（49.9 / ¥4）**——428B/23B")
rep("llm-stats 12/13 板 #41（46.99/44.18/36.36/34.65）", "llm-stats 12/16 板 #40（46.98/44.17/36.35/34.64）")

# --- Kimi K3.1 Pro bullet
rep("llm-stats 12/13 板 #10（53.41/52.42/40.36/39.87）。⚠️ 许可证未逐字核实；",
    "llm-stats 12/16 板 #10（53.34/52.33/40.21/39.76）。✅ 许可证已核实为 **Kimi K3.1 Pro License**（开源权重许可）；")

# --- 散点图 note
rep("模型（55 个；另有 3 个待评级不入图", "模型（56 个；另有 3 个待评级不入图")
rep("（Ember 线，条数 32→33）。\")",
    "（Ember 线，条数 32→33）；**12/16 再换一条**：DeepSeek Flash 线由 1017（`deepseek-v4.1-flash`）换成新入池的 **DeepSeek V4.1 Flash 1214**（其 llm-stats 首录仅 32.56 → 综合 35.7 暂居末段，见定位列说明）。\")")

# --- insert 读表提醒（12/16） before（12/13）
NEW_REMIND = (
    '- 🟡 **读表提醒（12/16）**：**本轮触发「新增模型」阈值（1 个入池）→ 推送简报**；能力分无一超 3（最大 **+0.7**，'
    'mimo-v2.5-pro，随新增尾部条目的 z 重锚定）、14 家标准输出价零变动。四点要点：① **llm-stats 12-15 板（构建戳 '
    '2026-12-15T20:30:35，三次 cachebuster 同字节 836,248B）TrueSkill 再标定**：条目 471→**472**（+1：DeepSeek-V4.1-Flash-1214 #151），'
    '在库 54 个模型里 46 个四维小幅下移 −0.01~−0.18（最大 ernie-5.5-flash Coding −0.18、kimi-k3.1-pro Coding −0.15），8 个不变；'
    '新入一条低分尾部条目把组内 z 拉回，综合分呈 **头部 −0.1、中后段 +0.1~+0.7**（最大 mimo-v2.5-pro +0.7，**非能力变化**）→ '
    '整组替换为 **2026-12-16 板**（55 个模型：删 215 行 / 插 219 行，benchmarks 361→365，无僵尸行）；② 🆕 **入池 1 个：'
    'DeepSeek V4.1 Flash 1214**（12-14，¥2/¥0.04/¥8 未变，MIT 权重，英伟达+昇腾 950DT 联合训练，PTC+CUA；llm-stats #151 '
    '32.56/31.76/24.10/23.59 → 综合 **35.7，全池第 55**，mimo-v2.5-pro 退至 56；AA max 档 40.64、单任务 $0.8575）；'
    '`deepseek-v4.1-flash`（1017）置 is_latest=0；⚠️ llm-stats 首录明显低于 1017 的 #25（49.30），与 AA 40.64 亦不一致 → '
    '**综合分被低口径拖住，不代表真实能力退步**；③ **待办清理**：**Gemini 4 Argon 自 12-15 起 deprecated**（API 路由 Carbon、'
    '按 Carbon 费率，挂牌价仍 $4/$20 → 不触发价格阈值）→ is_latest=0；**Kimi K3.1 Pro 许可补录**＝Kimi K3.1 Pro License；'
    '④ **只记档不入池**：字节 **Doubao-Seed-2.2-turbo / Coze-2.2-turbo**（12-15 方舟，¥3 入/¥45 音频/¥15 出、缓存 ¥0.15、1024K）、'
    '**Seed 2.2 Preview**（12-14 豆包工作，限时 0.05x 额度）、**MiniMax M4 Highspeed**（12-14 速度档，同智能、2×价 $1.60/$6.20）、'
    'Seed3D 3.0 / Seed-World-1.0 Preview、Lyria 3.5、Claude Duet GA / Claude Auto 路由、OpenAI Skydive（GPT-6.1 Terra 语音控屏）；'
    '1214 官方自报：TB4.1 61.1（1017 为 38.9）、OSWorld 2.1 83.3、SWE-sweep 13.1。'
)
anchor = 'out.append("- 🟡 **读表提醒（12/13）**'
assert s.count(anchor) == 1
s = s.replace(anchor, 'out.append(' + repr(NEW_REMIND) + ')\n' + anchor)

# --- append 12/16 changelog before text join
CHANGELOG = (
    '- **12/16 变更（日更；窗口 12/13→12/16 共 3 天；「新增模型」阈值触发 → 推送简报）**：① **llm-stats 板再次小幅重标定**：'
    '三次 cachebuster 三份 HTML 均 836,248B（构建戳 2026-12-15T20:30:35 / 20:29:46 / 20:30:10，解析逐条一致），条目 **471→472**'
    '（+1：`DeepSeek-V4.1-Flash-1214` #151，32.56）；在库 54 个模型里 **46 个四维小幅下移 −0.01~−0.18**（最大 ernie-5.5-flash '
    'Coding −0.18、kimi-k3.1-pro Coding −0.15），8 个不变 → 整组替换为 **2026-12-16 板**（55 个模型：删 215 行 / 插 219 行，'
    'benchmarks 361→365，无僵尸行）。② 🆕 **入池 1 个（境内外同一标准）**：**DeepSeek V4.1 Flash 1214**（12-14 晚，同一 API ID '
    '`deepseek-flash` 换权重；官方首次披露英伟达 GPU + 华为昇腾 950DT 联合训练；MIT 权重 HF/ModelScope；价格不变 ¥2/¥0.04/¥8、'
    '闲时 ¥1/¥0.02/¥4；1M ctx / 384K out / 图像输入；新增 PTC 并行工具调用与 CUA 强化；官方自报 TB 4.1 61.1 vs 1017 的 38.9、'
    'TB Science 0.1 46.5 vs 11.3、SWE-sweep 13.1 vs 4.9、OSWorld 2.1 83.3 vs 74.9、THU-ResearchMath 65.7 vs 42.7；'
    'llm-stats 首录 **#151（32.56/31.76/24.10/23.59）→ 综合 35.7，全池第 55**；AA 模型页（slug 沿用 `deepseek-v4-1-flash`）'
    'max 档 **40.64**、单任务 **$0.8575**、208k 输出 tok/任务、TB4.1 53.0%；`deepseek-v4.1-flash`（1017）is_latest 置 0，历史行保留。'
    '⚠️ llm-stats 首录分显著低于 1017（#25 49.30）且与 AA 40.64 不一致，**综合分偏低属口径/覆盖差，不是能力退步**。'
    '③ **待办清理**：**Gemini 4 Argon 12-15 起 deprecated**（AI Studio 不可选、API 自动路由 Carbon 并按 Carbon 费率，Contributor '
    '资格不随迁；自身挂牌价仍 $4/$20/$0.20 → 不触发价格阈值）→ is_latest 置 0；**Kimi K3.1 Pro license 补录**为 '
    'Kimi K3.1 Pro License。④ **14 家标准输出价零变动**：DeepSeek 官方价格页实读 1214 同价（峰 ¥2/¥0.04/¥8、闲 ¥1/¥0.02/¥4）、'
    'frontierterm 12-14 实读 OpenAI 6.3 Astra $8/$40、Sol $2/$10、Luna $0.10/$0.50，Anthropic Opus 5.5 $4/$20、Sonnet 5.5 $2/$10、'
    'Haiku 5.5 $0.10/$0.50，Google Carbon $4/$20、Hydrogen $1.50/$7.50，xAI Grok 4.7 $2/$6，Meta Wonder $4/$20、Spark 1.3 $1.25/$4.25、'
    'Ember $0.10/$0.50，阿里 Qwen4-Max $1.5/$4.5、Qwen3.8-Flash $0.15/$0.47 —— 逐值未动；3.8 Flash 促销 12-31 到期（官方仍注 '
    '"$1.50 starting January 1, 2027"）。⑤ **只记档不入池（无第三方分）**：字节 **Doubao-Seed-2.2-turbo / Coze-2.2-turbo**'
    '（12-15 火山方舟，¥3 入 / ¥45 音频 / ¥15 出，缓存 ¥0.15/¥2.25，输入 [0,1024]K，批量半价）、**Seed 2.2 Preview**（12-14 豆包工作，'
    '限时 0.05x 额度、无参数无基准）、**MiniMax M4 Highspeed**（12-14，同 M4 智能、输出 2~3×、价格翻倍 $1.60/$6.20/缓存 $0.10，'
    '仅按量付费——速度档不建行）、Seed3D 3.0、Doubao-Seed-World-1.0 Preview、Google Lyria 3.5（音乐）、Gemini Transcribe 1 / Live 1'
    '（12-10，语音专线）、Claude Duet GA 与 Claude Auto 模型路由（产品层）、OpenAI Skydive（12-14，GPT-6.1 Terra 语音控屏）、'
    'GPT-6.3 Astra 3x 额度永久化、xAI API 突发限速。⑥ 数据增量：model 58→59、price 129→131（+2，新模型 CN standard/offpeak）、'
    'benchmark 361→365、sources 399→404（+5）、signals 521→528（+7，均 B 站 1214 实测）；`task_cost.json` 56→57（1214 AA 实测 '
    '$0.8575、max 档；AA 暂只列一档 → 仅入 task_cost，effort_tiers.json 不动仍 24 个模型）。⑦ **能力分无一超 3**（最大 +0.7 '
    'mimo-v2.5-pro）；位次变动仅：muse-wonder ↔ deepseek-v4-pro（#32/#33）、deepseek-v4-flash ↔ ernie-5.1（#47/#48）、'
    'deepseek-v4.1-flash-1214 新入 #55、mimo-v2.5-pro 退 #56。⑧ vals.ai SWE-bench Verified 仍冻结在 2026-09-01，无增量。'
)
anchor2 = 'text = "\\n".join(out)'
assert s.count(anchor2) == 1
s = s.replace(anchor2, 'out.append(' + repr(CHANGELOG) + ')\n' + anchor2)

io.open(SRC, "w", encoding="utf-8").write(s)

# gen_scatter representative
SC = "gen_scatter.py"
t = io.open(SC, encoding="utf-8").read()
old = '"deepseek": ["deepseek-v4.1-flash", "deepseek-v4-pro"],'
new = '"deepseek": ["deepseek-v4.1-flash-1214", "deepseek-v4-pro"],'
assert t.count(old) == 1
t = t.replace(old, new)
io.open(SC, "w", encoding="utf-8").write(t)
print("prose patched OK")
