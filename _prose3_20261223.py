# -*- coding: utf-8 -*-
"""2026-12-23 prose part 3: read-the-table reminder + changelog entry."""
import io

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()

NEW_REMIND = (
    '- 🟡 **读表提醒（12/23）**：**本轮双阈值触发（新增模型 5 个 + 能力分 |Δ|>3 一个）→ 推送简报**；14 家标准输出价零变动。五点要点：'
    '① **llm-stats 12-23 板（三次 cachebuster：a 份 474 条＝12-20 板旧页丢弃；b/c 两份 485 条、解析结果逐字段一致，构建戳 2026-12-23T05:57）TrueSkill 再标定 + 扩容**：'
    '新增 11 条（在库/入池 7 条 + 库外 4 条）；**在库 61 个模型四维全线大幅下移**（Overall 普遍 −0.3~−1.1，GPT-6.2 Astra −2.0、Gemini 4 Neon −1.6、Carbon −1.1、Fable 5.2 −1.1；'
    'Coding/Agent 跌幅更大，Astra 6.3 Reasoning −2.6、Neon Coding −2.4）→ 整组替换为 **2026-12-23 板**（61 个模型：删 219 行 / 插 244 行，benchmarks 365→390，无僵尸行）；'
    'z 重锚定后综合分**头部 −0.7~−2.7、中段 −0.2~−0.9**（GPT-6.3 Astra −2.3、GPT-6.2 Astra −2.7、Gemini 4 Neon −2.2 最大），**这是成分 + 重标定效应，不是能力变化**；'
    '② 🆕 **入池 5 个（境内外同一标准）**：**Claude Opus 5.6**（Anthropic 12-21，$4/$0.20/$20 与上代同价，1M/128K，思考常开默认 medium；llm-stats 空降全站 #1 59.97/57.44/42.90/44.01，'
    'AA v5.1 max 64.82 / medium 58.91、单任务 medium $1.62 → 综合 63.2 全池第 2；`claude-opus-5-5` 置 is_latest=0）、**Claude Sonnet 5.6**（12-21，$2/$0.20/$10，Free 档新默认；'
    'llm-stats #7 55.60/52.88/40.30/42.87，AA max 59.14 / medium 49.07、单任务 $0.74 → 综合 59.6 第 6；`claude-sonnet-5-5` 置 is_latest=0）、'
    '**GPT-6.2 Cyber**（OpenAI 12-21，网络安全专用、Daybreak Red 受限；$40/$2/$200 ≤272K、超 272K $80/$300，1.05M/128K；llm-stats #13 52.35/46.59/40.09/39.72 → 综合 56.0 第 14；无 AA 页，task_cost 估算 $94.5）、'
    '**GPT-Ada**（OpenAI 12-21，Voyager 邀请制前沿模型，**无公开定价/模型 ID/上下文**；llm-stats #3 57.77/51.03/45.85/45.88 → 综合 62.1 第 3；有分无价 → 不给 price 行、不进散点图，task_cost 与 effort_tiers 亦不写）、'
    '**Kimi K3.2 Flash**（Moonshot 12-22，首款 Flash：1M 上下文、原生图片+视频入，¥2/¥0.04/¥8，缓存写 5min ¥2 / 1h ¥4；AA v5.1 max 42.86、单任务 $1.54 但每任务输出 27.7 万 token＝K3.1 Pro 的 3.4 倍；'
    'llm-stats 尚未收录 → **待评级**，无 composite；API 与权重「未来几周」才开放，open_weights 暂记 0）；'
    '③ 🔁 **两阈值边界说明**：**muse-ember-1.1 −3.8（47.3→43.5）** 是 llm-stats 本轮**首次补出其 Coding 维（18.71）** → 覆盖度补全拉低综合，不是退步；'
    '**deepseek-v4.1-flash-1214 +3.0（36.1→39.1）** 是 llm-stats 对其 Coding/Agent 大幅上修（+5.8/+7.0），恰好卡在 3 分线上；两个 12-20 入池的待评级模型本轮转正（Helium 53.5 第 20、Muse Glimmer 1.5 42.7 第 52）；'
    '④ **价格无误报**：14 家标准输出价零变动（DeepSeek 官方页 V4.1-Flash-1214 ¥2/¥4/¥8 未变；Kimi K3.1 Pro 仍 ¥13/¥68；Google 3.8 Flash 仍 $0.75 至 12-31；xAI 仍以 grok-4.7 为旗舰）；'
    '⑤ **只记档不入池**：腾讯 **Hy4.1 flash**（12-21 公测白名单，WorkBuddy 内显示 Hy4 flash dev；参数/评测/API 价均未公布）、腾讯 **Hy World 3**（12-22，3D 场景）、'
    '阿里 **Qwen-Image-Layered**（12-22，图像图层）、Meta **Muse Network**（产品）、Google **Gemini Titanium**（Fairwind Beacon 受限）、OpenAI **GPT-6.3 Astra Law**（无分）；'
    'xAI **Grok 4.8** 仍未发布（马斯克称本周 12-21~27 内，官方文档仍列 grok-4.7）；百度「文心 5.0 正式版」搜索命中为 **2026-01 旧闻**（日期混淆）。'
)
anchor = 'out.append(\'- 🟡 **读表提醒（12/20）**'
assert s.count(anchor) == 1
if '读表提醒（12/23）' not in s:
    s = s.replace(anchor, 'out.append(' + repr(NEW_REMIND) + ')\n' + anchor)

CHANGELOG = (
    '- **12/23 变更（日更；窗口 12/20→12/23 共 3 天；「新增模型」+「能力分 >3」双阈值触发 → 推送简报）**：① **llm-stats 板大重标定 + 扩容**：'
    '三次 cachebuster 中 a 份（474 条、构建 2026-12-21T23:43）与 12-20 板逐值相同 → 丢弃；b/c 两份各 485 条、解析逐字段一致，构建戳 2026-12-23T05:57:35/44 → 采信。'
    '条目 474→**485**（+11：Claude Opus 5.6 #1、GPT-Ada #3、Claude Sonnet 5.6 #7、GPT-6.2 Cyber #13、Gemini Helium #21、Muse Glimmer 1.5 (30B) #86、GPT-6.3 Astra Law #460 无分；'
    '另 4 条库外：SubQ Savant 1.5、INTELLECT-4、Nemotron Labs Cascade-3、Cohere Parse 5.1）。在库 61 个模型四维 Overall 普遍 −0.3~−1.1（GPT-6.2 Astra −2.03、Gemini 4 Neon −1.60、Carbon/Argon −1.14/−0.80、'
    'Fable 5.2 −1.07、GPT-6.3 Astra Reasoning −2.58、Neon Coding −2.43），加 6 个新条目后组内 z 重锚 → 综合分头部 −0.7~−2.7、中段 −0.2~−0.9 → 整组替换为 **2026-12-23 板**'
    '（61 个模型：删 219 行 / 插 244 行，benchmarks 365→390，无僵尸行）。② 🆕 **入池 5 个（境内外同一标准；有第三方分 + 有价目即建行）**：'
    '**claude-opus-5-6**（Anthropic 12-21 GA；$4/$0.20/$20 与 Opus 5.5 同价、1M/128K、思考常开默认 medium 五档；llm-stats #1 59.97/57.44/42.90/44.01 → 综合 63.2 第 2；'
    'AA v5.1 max 64.82 / xhigh 61.99 / high 61.20 / medium 58.91 / low 58.71，单任务 medium $1.62、max $11.56；官方 TB 4.1 73.0%、TB-Science 79.3%、Harvey 2219；fast mode $8/$40；`claude-opus-5-5` is_latest=0）、'
    '**claude-sonnet-5-6**（12-21 GA；$2/$0.20/$10，1M/128K，默认 medium，claude.ai Free 默认；llm-stats #7 55.60/52.88/40.30/42.87 → 综合 59.6 第 6；AA max 59.14 / medium 49.07，单任务 $0.74 / $7.89；'
    '官方 TB 4.1 67.9%；`claude-sonnet-5-5` is_latest=0）、**gpt-6.2-cyber**（OpenAI 12-21，GPT-6.2 Astra 网络安全后训练，Daybreak Red 受限、不在 ChatGPT；$40/$2/$200（≤272K）、长上下 $80/$4/$300，'
    '1.05M/128K；llm-stats #13 52.35/46.59/40.09/39.72 → 综合 56.0 第 14；ExploitBench Plus 82.7%；无 AA 页 → task_cost 按标准画像估 $94.5）、'
    '**gpt-ada**（OpenAI 12-21，Voyager 邀请制首个模型；无公开价/模型 ID/上下文，定价按案定制；llm-stats #3 57.77/51.03/45.85/45.88 → 综合 62.1 第 3；**有分无价**：无 price 行、task_cost/effort_tiers 不写、散点图脚注标注；'
    '系统卡：网络安全 Critical、生化/AI 自我改进 High）、**kimi-k3.2-flash**（Moonshot 12-22，首款 Flash；1M 上下文、原生图片+视频入；¥2/¥0.04/¥8，缓存写 5min ¥2 / 1h ¥4；API 与权重未来几周才开放 → open_weights=0、license 空；'
    'AA v5.1 max 42.86、单任务 $1.54，每任务输出 27.7 万 token；llm-stats 未收录 → 待评级）。'
    '③ 🔁 转正：`gemini-helium`（llm-stats 首录 #21 50.08/50.35/31.88/37.21 → 综合 53.5 第 20）、`muse-glimmer-1-5`（首录 #86 40.46/39.16/23.13/28.05 → 综合 42.7 第 52）均已入排名。'
    '④ **能力分变动**：**muse-ember-1.1 47.3→43.5（−3.8）**——llm-stats 首次补出其 Coding 维（18.71）属覆盖度补全；**deepseek-v4.1-flash-1214 36.1→39.1（+3.0）**——Coding/Agent 上修 +5.8/+7.0；'
    '其余全为榜单重标定所致（gpt-6.2-astra −2.7、gpt-6.3-astra −2.3、gemini-4-neon −2.2、gpt-6.2-sol −1.9、gemini-4-carbon −1.3、claude-fable-5-2 −1.1 …）。'
    '⑤ **14 家标准输出价零变动**（新模型另加 9 行价：Opus 5.6 / Sonnet 5.6 各 USD standard + CNY estimated + plan_equiv，GPT-6.2 Cyber USD standard + CNY estimated，Kimi K3.2 Flash CN standard；'
    'DeepSeek 官方页实读 1214 ¥2/¥0.04/¥8 未变、Kimi K3.1 Pro 仍 ¥13/¥68、Google 3.8 Flash 仍 $0.75 至 12-31、xAI 文档仍以 grok-4.7 为旗舰）。'
    '⑥ **只记档不入池**：腾讯 Hy4.1 flash（12-21 公测白名单）、腾讯 Hy World 3（12-22 3D 场景）、阿里 Qwen-Image-Layered（12-22 图层图像）、Meta Muse Network（产品）、Google Gemini Titanium（Fairwind Beacon 受限）、'
    'OpenAI GPT-6.3 Astra Law（无分）、GPT-6 Cyber（旧代 cyber，未入池）；xAI Grok 4.8 仍未发布；「百度文心 5.0 正式版 12-22」为 2026-01 旧闻（日期混淆，已剔除）。'
    '⑦ 数据增量：model 61→66、price 136→145（+9）、benchmark 365→390、sources 411→426（+15）、signals 542→558（+16）；`task_cost.json` 59→63（+4：Opus 5.6、Sonnet 5.6、Kimi K3.2 Flash 实测 + GPT-6.2 Cyber 估算；GPT-Ada 无价不写）；'
    '`effort_tiers.json` 24→26（+Opus 5.6、Sonnet 5.6，均 5 档）；scatter 代表集换 4 条线：Anthropic Opus/Sonnet→5.6、Google Hydrogen→Helium、Meta 新增 Glimmer 1.5（33→34 个）。'
    '⑧ vals.ai SWE-bench Verified 仍冻结 2026-09-01。'
)
anchor2 = 'text = "\\n".join(out)'
assert s.count(anchor2) == 1
if '12/23 变更（日更；窗口 12/20→12/23' not in s:
    s = s.replace(anchor2, 'out.append(' + repr(CHANGELOG) + ')\n' + anchor2)

io.open(SRC, "w", encoding="utf-8").write(s)
print("prose3 patched OK")
