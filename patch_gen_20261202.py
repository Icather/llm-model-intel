# -*- coding: utf-8 -*-
"""Patch generate_master.py for the 2026-12-02 build (4 hardcoded spots + prose)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "generate_master.py")
s = open(P, encoding="utf-8").read()
orig = s

# ---- 1. header date -----------------------------------------------------------
old = 'out.append(f"> 更新时点：**2026-11-29** ｜ 能力分'
new = 'out.append(f"> 更新时点：**2026-12-02** ｜ 能力分'
assert s.count(old) == 1, "header anchor"
s = s.replace(old, new)

# ---- 2. md_path ---------------------------------------------------------------
old = 'md_path = os.path.join(HERE, "master_table_20261129.md")'
new = 'md_path = os.path.join(HERE, "master_table_20261202.md")'
assert s.count(old) == 1, "md_path anchor"
s = s.replace(old, new)

# ---- 3. new "read the table" bullet, newest first -----------------------------
BULLET_TXT = (
    "- 🟡 **读表提醒（12/02）**：**Gemini 4 Carbon 与 Argon 的引入期价 11-30 到期，"
    "12-01 起标准档翻倍 `$2/$10 → $4/$20`**（缓存输入 $0.10→$0.20，Batch/Flex 同翻倍）——"
    "这是本期**唯一**触发阈值的变动（输入与输出同涨 100%）。三点解读："
    "① **不是「涨价公告」而是「引入期结束」**：Carbon 11-10 GA 时 Google 就写明 $2/$10 只到 11-30，属预约好的台阶；"
    "② 涨价后 **Carbon 与 Argon 同价不同能**——llm-stats 差 3.8 分（59.2 vs 55.1）、AA 高 9 分 → "
    "**Argon 的性价比叙事终结，同预算直接选 Carbon**；"
    "③ **同门并未齐涨**：Neon $3/$15、Hydrogen $1.50/$7.50 不变，Argon 的 Contributor 档 $1/$5（以数据换折扣）也不涨 → "
    "Google 4 代内部价差从「Carbon 比 Neon 便宜 33%」翻成「贵 33%」。"
    "llm-stats 板本轮依旧零变动（连续第四次），能力分与位次**一个字没变**。"
)
NEW_BULLET = "out.append(" + repr(BULLET_TXT) + ")\n"
anchor = 'out.append("- 🟡 **读表提醒（11/29）**：'
assert s.count(anchor) == 1, "read-notice anchor"
s = s.replace(anchor, NEW_BULLET + anchor)

# ---- 4. changelog entry (append after the 11/29 entry, keep chronological) -----
NEW_ENTRY = (
    "- **12/02 变更（日更；窗口 11/29→12/02 共 3 天；「标准输出价 >10%」阈值触发 → 推送简报）**："
    "① **唯一实质变动＝Google Gemini 4 Carbon / Argon 引入期价到期**：11-10 GA 时 Google 即写明 $2/$10「through November 30, 2026」，"
    "**12-01 起标准档为 $4 输入 / $20 输出**（缓存输入 $0.10→$0.20，Batch/Flex 由 $1/$5 涨到 $2/$10）＝ **输入与输出同涨 100%**。"
    "已按官方页重写两模型的 `standard`(USD) / `estimated`(CNY 28.4 / 142) / `plan_equiv`(¥1.647 / ¥8.236) 三档价格行"
    "（先 DELETE 后 seed，价格行 120 不变、无僵尸行）。**同门未齐涨**：Neon $3/$15、Hydrogen $1.50/$7.50、Argon Contributor 档 $1/$5 均不变 → "
    "Carbon 相对 Neon 的溢价由 −33% 翻成 +33%，**Argon 与 Carbon 正式同价（$4/$20）而综合分差 3.8（59.2 vs 55.1）、AA 差 9 分 → Argon 性价比叙事终结**。"
    "② **llm-stats 连续第四次「板未动」**：三次不同 cachebuster 中 2 份字节几乎一致（812,606 / 812,537B）、构建戳 **2026-12-01T20:31**（当天），"
    "第 3 份是 11-23 旧页（812,633B）已丢弃；解析 456 条目与 11/22 板**逐模型逐 metric 完全相同（0 改 / 0 增 / 0 减）**→ 不做整组替换，"
    "**全池 51 个评分模型分数与位次零变动**（重算前后逐值比对 51/51 相同，max |Δ| = 0.0）。"
    "③ **无新增/下线模型**：14 家跟踪厂商在 11/29–12/02 无新通用文本旗舰（Kimi 的 app 端「K3.1 模型上线」是同一模型的客户端铺开；"
    "Qwen4-Max 只是输出提速至 100+ tok/s、价格不变）。库外只记档：阶跃 **Step 5**（12-01，600B/27B MoE、闭源权重、$1/$2.70、AA 智能指数 40）、"
    "Amazon **Ergo**（12-01，1.1T/55B 激活、开源权重、Bedrock $1/$3、400+ tok/s on Trainium3）；"
    "垂类只记档：阿里 **Qwen-Audio-3.1-Live**（全双工语音）、字节 **Seed Audio 1.5**、小米 **Xiaomi-Lens-0**（4B 视觉定位/分割/VQA）。"
    "④ **其余 13 家标准价零变动**：DeepSeek 官方中文价格页与 11/29 **逐字节相同**；智谱 GLM-5.3 ¥8/¥28、GLM-5.3-Flash ¥0.8/¥2.8"
    "（**GLM-5.4 官方 Model API 仍未开放**，库内仍是火山引擎 Trae 渠道价 `estimated`）；阿里 Qwen4-Max ¥10/¥30、Kimi K3.1 Pro ¥13/¥68、"
    "MiniMax M3.1 Flash ¥1/¥4、混元 Hy4 ¥6/¥18 与 Hy4 flash ¥0.5/¥2、豆包 ¥30、MiMo ¥6、ERNIE ¥8（千帆五折 11-30 到期、标准价不变）、"
    "Anthropic Fable 5.2 $8/$40 系、OpenAI GPT-6.2 $8/$40 与 $2/$10、xAI Grok 4.7 $2/$6、Meta Muse Wonder $4/$20 —— 全部与库内逐值一致。"
    "⑤ **vals.ai SWE-bench Verified 榜期仍为 2026-09-01**（页面摘要原文「As of September 1, 2026」，Opus 5 97.00% 居首），88 条目未变。"
    "⑥ **注记刷新（不改分不改价）**：`glm-5.4`（**GLM-5.5 仍定 12 月发布**，智谱 IR 与高管否认路透 11-26 的延期传闻，高盛纪要：参数为 5.4 的 4 倍、"
    "全新架构、预训练已完成、后训练收尾）；`hy4-flash`（WorkBuddy 侧限免延至 12-31，TokenHub 五折已于 11-30 到期）；"
    "`ernie-5.5-flash`（五折到期，权重 11-24/25 已以 Apache-2.0 全量放出）；`qwen4-max`（输出 100+ tok/s、价格不变）；"
    "`gemini-4-carbon` / `gemini-4-argon`（价格台阶）。另记 Anthropic **下一代模型预训练推迟至少六周**、CEO 呼吁为前沿 AI 限速（日程/政策事件）。"
    "⑦ 本轮数据增量：model 54 不变、price **120 不变**（2 模型 ×3 档改值）、benchmark 346 不变、sources 374→380、signals 491→496；"
    "`effort_tiers.json` / `task_cost.json` 不动（无新模型、无分变动、无档位变化）。"
)
lines = s.split("\n")
idx = None
for i, ln in enumerate(lines):
    if ln.startswith("out.append('- **11/29 变更（日更；窗口 11/25→11/29"):
        idx = i
assert idx is not None, "changelog anchor"
lines.insert(idx + 1, "out.append(" + repr(NEW_ENTRY) + ")")
s = "\n".join(lines)

assert s != orig
open(P, "w", encoding="utf-8").write(s)
print("patched generate_master.py")

# ---- 5. gen_scatter.py --------------------------------------------------------
Q = os.path.join(HERE, "gen_scatter.py")
t = open(Q, encoding="utf-8").read()
o1 = 'OUT = os.path.join(HERE, "scatter_20261129.html")'
n1 = 'OUT = os.path.join(HERE, "scatter_20261202.html")'
assert t.count(o1) == 1, "scatter OUT"
t = t.replace(o1, n1)
o2 = 'DATE = "2026-11-29"'
n2 = 'DATE = "2026-12-02"'
assert t.count(o2) == 1, "scatter DATE"
t = t.replace(o2, n2)
open(Q, "w", encoding="utf-8").write(t)
print("patched gen_scatter.py")
