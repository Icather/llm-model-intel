# -*- coding: utf-8 -*-
"""2026-12-23 daily update (window 12/20 -> 12/23, 3 days).

Findings:
  1. llm-stats 12-23 board big recalibration. 3 cachebusters: a=474 rows
     (identical to the 12-20 board, build 2026-12-21T23:43 — dropped as stale),
     b/c=485 rows each, byte-identical parsed content, build 2026-12-23T05:57.
     +11 entries, all tracked-vendor or record-only:
        #1 Claude Opus 5.6, #3 GPT-Ada (no price), #7 Claude Sonnet 5.6,
        #13 GPT-6.2 Cyber, #21 Gemini Helium (was our unrated row),
        #86 Muse Glimmer 1.5 (30B) (was our unrated row), #460 GPT-6.3 Astra Law
        (no scores); plus non-tracked SubQ Savant 1.5, INTELLECT-4,
        Nemotron Labs Cascade-3.
     Whole-group replacement, board_date 2026-12-23.
  2. NEW models into pool (境内外同一标准):
       - Claude Opus 5.6 (Anthropic 2026-12-21): $4/$0.20/$20, 1M ctx / 128K out,
         adaptive thinking always on, default medium, 5 effort levels; llm-stats
         #1 59.97/57.44/42.90/44.01; AA v5.1 max 64.82 / medium 58.91. claude-opus-5-5
         is_latest -> 0.
       - Claude Sonnet 5.6 (Anthropic 2026-12-21): $2/$0.20/$10, 1M ctx / 128K out,
         default medium; llm-stats #7 55.60/52.88/40.30/42.87; AA max 59.14 /
         medium 49.07; new Free-plan default. claude-sonnet-5-5 is_latest -> 0.
       - GPT-6.2 Cyber (OpenAI 2026-12-21): cyber specialist on GPT-6.2 Astra,
         Daybreak Red only; $40/$2/$200 short (<=272K), $80/$4/$300 long,
         1.05M ctx / 128K out; llm-stats #13 52.35/46.59/40.09/39.72.
       - GPT-Ada (OpenAI 2026-12-21): Voyager program, invitation-only; NO public
         price / API id / context; llm-stats #3 57.77/51.03/45.85/45.88 -> scored
         but unpriced (no price rows, excluded from scatter x-axis).
       - Kimi K3.2 Flash (Moonshot 2026-12-22): first Flash model; 1M ctx, native
         image+video input; ¥2/¥0.04/¥8, 1h cache write ¥4; API + weights in the
         coming weeks; AA v5.1 max 42.86 ($1.54/task, 277K out tok/task);
         llm-stats not yet -> 待评级.
  3. Record-only: Tencent Hy4.1 flash (12-21 public beta whitelist, no price/no
     scores), Tencent Hy World 3 (12-22, 3D scene), Alibaba Qwen-Image-Layered
     (12-22, image), Meta Muse Network (product, 12-21), Google Gemini Titanium
     (cyber, Fairwind Beacon restricted), GPT-6.3 Astra Law (no scores);
     Baidu ERNIE 5.0 "正式版" search hit is January 2026 news (date-confusion),
     xAI Grok 4.8 still not released (Musk targeted week of 12-21; docs still
     list grok-4.7).
  4. Price: 14 vendors' standard output prices unchanged. New-model rows added
     (Anthropic x2, OpenAI cyber, Kimi flash). Anthropic/OpenAI/DeepSeek/Kimi/
     Google/xAI official pages re-read; 3.8 Flash still $0.75 (promo to 12-31).
"""
import json
import os
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
BASE = "baseline.json"
DB = "llm_intel.db"
TODAY = "2026-12-23"

b = json.load(open(BASE, encoding="utf-8"))
models = {m["id"]: m for m in b["models"]}

# ============================================================ 1. new models
NEW_MODELS = [
    {
        "id": "claude-opus-5-6",
        "vendor_id": "anthropic",
        "name": "Claude Opus 5.6",
        "generation": "5.6",
        "tier": "flagship",
        "release_date": "2026-12-21",
        "release_precision": "day",
        "arch": "1M unified context; adaptive thinking always on (low/medium/high/xhigh/max); 128K max output",
        "context_in": 1000000,
        "context_out": 128000,
        "multimodal_in": 1,
        "open_weights": 0,
        "license": "Proprietary",
        "is_latest": 1,
        "notes": (
            "🆕 **12-21 发布、12-23 入池（直接进排名）**：Anthropic 新一代 Opus，主打长时程智能体编码与知识工作；"
            "**$4 入 / $0.20 缓存读 / $20 出**（与 Opus 5.5 同价），1M 上下文 / 128K 输出，思考常开（自适应，默认 medium，五档 low→max），"
            "知识截止 2026-10；Claude API / Bedrock / Google Cloud / Microsoft Foundry 全平台可用，self-serve 须 30 天数据保留（ZDR 仅企业版）。"
            "**llm-stats 12-23 板空降全站 #1**（59.97/57.44/**42.90**/44.01）——反超 Fable 5.2（58.25）；"
            "AA 智能指数 v5.1：**max 64.82**、xhigh 61.99、high 61.20、**默认 medium 58.91**、low 58.71；AA 单任务成本 medium **$1.62** / max $11.56。"
            "官方自报（最高档）：Terminal-Bench 4.1 73.0%、TB-Science 79.3%、FrontierCode 2.0 57.6%、Harvey LAB 2219、AutomationBench 63.0%、BenchCAD 2.1 91.4%。"
            "相对 Opus 5.5 的亮点在视觉/空间推理（3D 建模、图表阅读、前端）；安全侧对生物/网络安全/LLM 预训练/密码学请求会重定向回旧模型；"
            "Google Cloud 已上 **fast mode $8/$40**（最高 2.5× 速）。`claude-opus-5-5` 置 is_latest=0（仍计分）。"
        ),
    },
    {
        "id": "claude-sonnet-5-6",
        "vendor_id": "anthropic",
        "name": "Claude Sonnet 5.6",
        "generation": "5.6",
        "tier": "flagship",
        "release_date": "2026-12-21",
        "release_precision": "day",
        "arch": "1M unified context; adaptive thinking always on (low/medium/high/xhigh/max); 128K max output",
        "context_in": 1000000,
        "context_out": 128000,
        "multimodal_in": 1,
        "open_weights": 0,
        "license": "Proprietary",
        "is_latest": 1,
        "notes": (
            "🆕 **12-21 发布、12-23 入池（直接进排名）**：Anthropic 中档主力，面向范围明确的编码/智能体/企业工作负载；"
            "**$2 入 / $0.20 缓存读 / $10 出**（与 Sonnet 5.5 同价），1M 上下文 / 128K 输出，思考常开（默认 medium，五档），"
            "知识截止 2026-10；**成为 claude.ai Free 档默认模型**。"
            "**llm-stats 12-23 板 #7**（55.60/52.88/**40.30**/**42.87**）——Agent 分项 42.87 为全站前列；"
            "AA 智能指数 v5.1：**max 59.14**、xhigh 57.40、high 54.25、**默认 medium 49.07**（★去掉了旧代 medium 档偏低的问题，max 与 medium 跨 10 分）、low 45.92；"
            "AA 单任务成本 medium **$0.74** / max $7.89；Anthropic 自述默认档在 Claude Code 里比 Sonnet 5.5 多花约 10% token。"
            "官方自报（最高档）：Terminal-Bench 4.1 67.9%、TB-Science 74.9%、FrontierCode 2.0 52.1%、AutomationBench 50.0%、BenchCAD 2.1 82.0%、CVE Rediscovery 85.6%。"
            "`claude-sonnet-5-5` 置 is_latest=0（仍计分）。"
        ),
    },
    {
        "id": "gpt-6.2-cyber",
        "vendor_id": "openai",
        "name": "GPT-6.2 Cyber",
        "generation": "6.2",
        "tier": "flagship",
        "release_date": "2026-12-21",
        "release_precision": "day",
        "arch": "GPT-6.2 Astra cybersecurity post-train; text in/out; 1.05M context",
        "context_in": 1050000,
        "context_out": 128000,
        "multimodal_in": 0,
        "open_weights": 0,
        "license": "Proprietary",
        "is_latest": 1,
        "notes": (
            "🆕 **12-21 发布、12-23 入池**：OpenAI 网络安全专用推理模型（基于 GPT-6.2 Astra 专项训练），面向 **Daybreak Red** 获批机构，"
            "不在 ChatGPT 提供，需 API 组织获 Daybreak Red 权限（Responses API `access_programs.cyber=daybreak_red`）。"
            "**$40 入 / $2 缓存读 / $200 出**（输入 ≤272K；>272K 整单升档 $80/$4/$300；缓存写 $50/30min、$100/12h），1.05M 上下文 / 128K 输出。"
            "**llm-stats 12-23 板 #13**（52.35/46.59/**40.09**/39.72）——低于 GPT-6.3 Astra（55.78）但高于 GPT-6.2 Sol；"
            "无 AA 模型页。官方/第三方口径：ExploitBench Plus（52 道 Chrome 漏洞题）**82.7%** 达成任意代码执行（GPT-6.3 Astra 71.2%、Gemini Titanium 63.5%、Claude Mythos 5.2 36.5%）；"
            "可无源码对二进制/固件挖洞并打补丁；上一代 GPT-6 Cyber 定价 $20/$100。⚠️ 受限访问 + 领域专用，价格是通用旗舰的 5 倍档。"
        ),
    },
    {
        "id": "gpt-ada",
        "vendor_id": "openai",
        "name": "GPT-Ada",
        "generation": "Ada",
        "tier": "flagship",
        "release_date": "2026-12-21",
        "release_precision": "day",
        "arch": "frontier reasoning model (text/image/audio in, text out); 上下文与参数未公布",
        "context_in": None,
        "context_out": None,
        "multimodal_in": 1,
        "open_weights": 0,
        "license": "Proprietary",
        "is_latest": 1,
        "notes": (
            "🆕 **12-21 发布、12-23 入池（有第三方分、无公开定价 → 有分无价，不进散点图）**：OpenAI 新计划 **Voyager** 的首个模型，"
            "**仅向通过审核的企业/研究机构邀请开放**（经 Codex / API / 合作平台），**未公布 API 定价、模型 ID、上下文与通用可用日期**，"
            "官方称收费「完全定制、甚至挂钩营收分成」。定位不是通用对话而是硬工程：仅凭文字规格从零设计 64 位乱序 RISC-V 核（最高档 90% 设计达标、"
            "平均估算吞吐 5.0× 参考核，GPT-6.3 Astra 2.1×）、GPU kernel 优化（SemiAnalysis 估算 1 亿美元硬件账单可降至最低 2800 万美元）、"
            "机器人控制（BEHAVIOR-1K 60.8% vs Astra 40.4%）、动画/游戏/科研预印本。"
            "**llm-stats 12-23 板空降全站 #3**（57.77/51.03/**45.85**/**45.88**）——Coding/Agent 两项均高于 GPT-6.3 Astra（42.15/42.44），Overall 亦高 2.0；"
            "无 AA 模型页。⚠️ 系统卡自评：网络安全能力达 Critical，生化与 AI 自我改进达 High（故限制访问）。"
        ),
    },
    {
        "id": "kimi-k3.2-flash",
        "vendor_id": "moonshot",
        "name": "Kimi K3.2 Flash",
        "generation": "K3.2",
        "tier": "flash",
        "release_date": "2026-12-22",
        "release_precision": "day",
        "arch": "MoE (params undisclosed); 1M context; native image+vendor video input, text out",
        "context_in": 1000000,
        "context_out": None,
        "multimodal_in": 1,
        "open_weights": 0,
        "license": None,
        "is_latest": 1,
        "notes": (
            "🆕 **12-22 发布、12-23 入池（待评级，llm-stats 尚未收录）**：月之暗面首款 Flash 轻量模型，主打高频/低成本；"
            "1M 上下文、原生图片+视频输入；**¥2 入 / ¥0.04 缓存读 / ¥8 出**（缓存写入 5min ¥2、1h ¥4）——输出较 K3.1 Pro 的 ¥68 低约 88%，"
            "与 DeepSeek V4.1 Flash 高峰价同档（但无闲时半价）；已适配昇腾 950DT / 平头哥真武 890。"
            "⚠️ **API 与权重均「未来几周内」开放**：截至 12-23 Kimi 开放平台未上该模型、权重未放（许可未知）→ open_weights 暂记 0。"
            "**AA 智能指数 v5.1 max 42.86**（仅 max 一档，与 K3.1 Pro 的 43 持平、高于 Qwen4 Max 与 DS V4.1 Flash 1214），"
            "AA 单任务成本 **$1.54** 但每任务平均输出 **27.7 万 token（K3.1 Pro 的 3.4 倍，全站最高之列）**；AA-Briefcase 1747 Elo ≈ GPT-6.3 Astra 1750。"
            "官方自报 33 项测试胜 DS 1214 29 项（Coding Bench 74.0、APEX-Agents 76.2、TB 4.1 60.6）；官方列出三局限：话痨、Max 档过度思考、偶发越界读文件。"
            "→ 定位：**给 K3.1 Pro 当并行子 Agent 的便宜手脚**；llm-stats 未收录 → 待评级，无 composite。"
        ),
    },
]

have_model = {m["id"] for m in b["models"]}
added_models = 0
for m in NEW_MODELS:
    if m["id"] in have_model:
        models[m["id"]].update(m)
        continue
    b["models"].append(m)
    models[m["id"]] = m
    have_model.add(m["id"])
    added_models += 1

# is_latest rollover + note appends
for mid, tag in [
    ("claude-opus-5-5", "2026-12-23：Claude Opus 5.6（12-21）发布，本行 is_latest 置 0"),
    ("claude-sonnet-5-5", "2026-12-23：Claude Sonnet 5.6（12-21）发布，本行 is_latest 置 0"),
]:
    m = models.get(mid)
    if m is not None:
        m["is_latest"] = 0
        full = " ｜**" + tag + "**（历史行保留，仍计分）。"
        if tag not in (m.get("notes") or ""):
            m["notes"] = (m.get("notes") or "") + full

# models that were 待评级 last run and are now covered by llm-stats
for mid, tag in [
    ("gemini-helium", "2026-12-23：llm-stats 12-23 板首录 #21（50.08/50.35/31.88/37.21）→ 转入排名、已有 composite"),
    ("muse-glimmer-1-5", "2026-12-23：llm-stats 12-23 板首录 #86（40.46/39.16/23.13/28.05）→ 转入排名、已有 composite"),
]:
    m = models.get(mid)
    if m is not None:
        tag2 = " ｜**" + tag + "**。"
        if tag not in (m.get("notes") or ""):
            m["notes"] = (m.get("notes") or "") + tag2

# ============================================================ 2. prices
NEW_PRICES = [
    {"model_id": "claude-opus-5-6", "region": "INTL", "currency": "USD", "scenario": "standard",
     "input_per_m": 4.0, "cached_per_m": 0.2, "output_per_m": 20.0,
     "source_url": "https://platform.claude.com/docs/en/about-claude/models/overview", "captured_at": TODAY},
    {"model_id": "claude-opus-5-6", "region": "INTL", "currency": "CNY", "scenario": "estimated",
     "input_per_m": 28.4, "output_per_m": 142.0,
     "source_url": "USD 4/20 @ 7.1", "captured_at": TODAY},
    {"model_id": "claude-opus-5-6", "region": "INTL", "currency": "CNY", "scenario": "plan_equiv",
     "input_per_m": 0.705, "cached_per_m": 0.035, "output_per_m": 3.523,
     "source_url": "same list price & plan as Claude Opus 5.5 (k=2.5%, pending recompute on new tiers)",
     "captured_at": TODAY},
    {"model_id": "claude-sonnet-5-6", "region": "INTL", "currency": "USD", "scenario": "standard",
     "input_per_m": 2.0, "cached_per_m": 0.2, "output_per_m": 10.0,
     "source_url": "https://platform.claude.com/docs/en/about-claude/models/overview", "captured_at": TODAY},
    {"model_id": "claude-sonnet-5-6", "region": "INTL", "currency": "CNY", "scenario": "estimated",
     "input_per_m": 14.2, "output_per_m": 71.0,
     "source_url": "USD 2/10 @ 7.1", "captured_at": TODAY},
    {"model_id": "claude-sonnet-5-6", "region": "INTL", "currency": "CNY", "scenario": "plan_equiv",
     "input_per_m": 0.355, "cached_per_m": 0.035, "output_per_m": 1.775,
     "source_url": "same list price & plan as Claude Sonnet 5.5 (k=2.5%, pending recompute on new tiers)",
     "captured_at": TODAY},
    {"model_id": "gpt-6.2-cyber", "region": "INTL", "currency": "USD", "scenario": "standard",
     "input_per_m": 40.0, "cached_per_m": 2.0, "output_per_m": 200.0,
     "source_url": "https://developers.openai.com/api/docs/models/gpt-6.2-cyber (short <=272K; long $80/$300), unrestricted tier price",
     "captured_at": TODAY},
    {"model_id": "gpt-6.2-cyber", "region": "INTL", "currency": "CNY", "scenario": "estimated",
     "input_per_m": 284.0, "output_per_m": 1420.0,
     "source_url": "USD 40/200 @ 7.1", "captured_at": TODAY},
    {"model_id": "kimi-k3.2-flash", "region": "CN", "currency": "CNY", "scenario": "standard",
     "input_per_m": 2.0, "cached_per_m": 0.04, "output_per_m": 8.0,
     "source_url": "https://platform.kimi.com/docs/pricing/chat", "captured_at": TODAY},
]  # no international USD rate published for K3.2 Flash yet -> CN row only
have_price = {(p["model_id"], p.get("scenario", "standard"), p.get("currency"), p.get("input_per_m")) for p in b["prices"]}
added_price = 0
for p in NEW_PRICES:
    key = (p["model_id"], p["scenario"], p["currency"], p["input_per_m"])
    if key in have_price:
        continue
    b["prices"].append(p)
    have_price.add(key)
    added_price += 1

# ============================================================ 3. llm-stats whole-group replacement
ls_rows = json.load(open("_ls_rows_20261223.json", encoding="utf-8"))
ls_rows = [x for x in ls_rows if x.get("board_date") == TODAY]
REFRESHED = sorted({x["model_id"] for x in ls_rows})
b["benchmarks"] = [x for x in b["benchmarks"]
                   if not (str(x["leaderboard"]).startswith("llm-stats") and x["model_id"] in REFRESHED)]
con = sqlite3.connect(DB)
cur = con.cursor()
q = ",".join("?" * len(REFRESHED))
cur.execute("DELETE FROM benchmarks WHERE leaderboard LIKE ? AND model_id IN (%s)" % q,
            ("llm-stats-%",) + tuple(REFRESHED))
con.commit()
print("deleted llm-stats rows:", cur.rowcount, "for", len(REFRESHED), "models")
con.close()

have_bench = {(x["model_id"], x["leaderboard"], x["metric"], x.get("board_date")) for x in b["benchmarks"]}
added_bench = 0
for x in ls_rows:
    key = (x["model_id"], x["leaderboard"], x["metric"], x["board_date"])
    if key in have_bench:
        continue
    b["benchmarks"].append(x)
    have_bench.add(key)
    added_bench += 1

# ============================================================ 4. sources
NEW_SOURCES = [
    {"platform": "blog", "url": "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6",
     "title": "Anthropic 官方：Introducing Claude Opus 5.6 and Claude Sonnet 5.6（12-21）",
     "excerpt": "Opus 5.6 $4/$20、Sonnet 5.6 $2/$10 与原价相同；1M 上下文 / 128K 输出、思考常开（默认 medium，五档 effort）；"
                "官方自报最高档：Opus 5.6 Terminal-Bench 4.1 73.0%、TB-Science 79.3%、FrontierCode 2.0 57.6%、Harvey LAB 2219、"
                "AA Intelligence Index v5.1 65、AutomationBench 63.0%、BenchCAD 2.1 91.4%；Sonnet 5.6 TB 4.1 67.9%、AA 59、BenchCAD 82.0%；"
                "Sonnet 5.6 成为 claude.ai Free 档默认模型；Opus 5.6 fast mode（Google Cloud 先行）$8/$40、最高 2.5× 速；"
                "生物/网络安全/LLM 预训练/密码学请求默认重定向至旧模型。",
     "tags": "anthropic,claude-opus-5-6,claude-sonnet-5-6,release,benchmark"},
    {"platform": "docs", "url": "https://platform.claude.com/docs/en/about-claude/models/overview",
     "title": "Claude 模型总览（12-23 实读）：Opus 5.6 / Sonnet 5.6 均已列为 Latest models",
     "excerpt": "Claude Opus 5.6：claude-opus-5-6，$4 in / $20 out per MTok，1M 上下文 / 128K 输出，默认 effort medium，知识截止 Oct 2026；"
                "Claude Sonnet 5.6：claude-sonnet-5-6，$2 / $10，1M / 128K，默认 medium；Fable 5.2 $8/$40、Haiku 5.5 自 $0.10/$0.50 仍在售；"
                "Opus 5.5、Sonnet 5.5 仍在 All models 列表中（$4/$20、$2/$10 未变）。",
     "tags": "anthropic,claude-opus-5-6,claude-sonnet-5-6,pricing,verified"},
    {"platform": "docs", "url": "https://deploymentsafety.openai.com/gpt-ada",
     "title": "OpenAI 系统卡附录：GPT-Ada（Voyager 邀请制预览）",
     "excerpt": "GPT-Ada 通过 OpenAI 与云伙伴以「有限的、邀请制预览」提供给经审核企业，须通过资格检查并接受比 Usage Policies 更严的预览条款；"
                "接受文本/图像/音频输入、输出文本。Epoch AI 预发布评估：GPT-Ada 在几乎所有未饱和基准上优于 GPT-6.2 Astra，"
                "预算 $300/题下 Lean 证明 25/68（GPT-6.2 Astra 7/68），Mirrorcode 91%（Astra 68%，Fable 5.2 99%）；"
                "OpenAI 评估其在网络安全上达 Critical、生化与 AI 自我改进达 High。",
     "tags": "openai,gpt-ada,release,system-card"},
    {"platform": "news", "url": "https://www.thepaper.cn/newsDetail_forward_34757870",
     "title": "澎湃：OpenAI 推出 Voyager 计划并发布 GPT-Ada（12-21）",
     "excerpt": "GPT-Ada 面向企业与研究机构、邀请制限量开放，尚未面向公众；官方展示：仅凭文字规格设计 64 位 RISC-V 核，最高推理强度下 90% 设计满足全部测试、"
                "平均估算吞吐为参考核 5.0 倍（GPT-6.3 Astra 2.1×、GPT-6.2 Astra 1.6×）；Codex 同延迟下吞吐 +30%；"
                "机器人控制、3D 场景、动画与游戏开发；未公布 API 价格。",
     "tags": "openai,gpt-ada,release,robotics"},
    {"platform": "docs", "url": "https://developers.openai.com/api/docs/models/gpt-6.2-cyber",
     "title": "OpenAI 模型页：GPT-6.2 Cyber（12-23 实读）——$40/$200，长上下文 $80/$300",
     "excerpt": "gpt-6.2-cyber：授权安全研究专用推理模型；需 API 组织具备 Daybreak Red 访问权限并在 Responses API 设 access_programs.cyber=daybreak_red；"
                "1,050,000 上下文、最多 922,000 输入、128,000 输出；≤272K 输入：$40 入 / $2 缓存读 / $50 缓存写(30m) 或 $100(12h) / $200 出；"
                "超过 272K：$80 入 / $4 缓存读 / $300 出。",
     "tags": "openai,gpt-6.2-cyber,pricing,verified"},
    {"platform": "news", "url": "https://netpractitioner.com/story/2026-12-21-openai-gpt-6-2-cyber-daybreak-red-launch-announced",
     "title": "GPT-6.2 Cyber 发布（12-21）：Daybreak Red 获批客户，API/Codex/Bedrock 可用，不在 ChatGPT 提供",
     "excerpt": "12-21 OpenAI 推出面向网络安全（挖洞、写补丁、验证绕过）的 GPT-6.2 Cyber，含无源码对编译后二进制/固件分析；"
                "仅限获单独模型批准的 Daybreak Red 客户，经 API、Codex 与 Amazon Bedrock（合格客户）调用；"
                "定价 $40/$200（≤272K 输入），超 272K 升 $80/$300，约 1.05M 上下文；基准为厂商自报未经独立复核；接续 12-02 早期访问预告。",
     "tags": "openai,gpt-6.2-cyber,release,cyber"},
    {"platform": "blog", "url": "https://www.kimi.com/blog/kimi-k3-2-flash",
     "title": "Kimi 官方博客：Meet Kimi K3.2 Flash（12-22）",
     "excerpt": "月之暗面首款 Flash 模型：1M 上下文、原生图片与视频输入；官方自报 33 项测试中 29 项优于 DeepSeek V4.1 Flash 1214，"
                "内部 Coding Bench 74.0、APEX-Agents 76.2、Terminal-Bench 4.1 60.6；定位「Pro 做大脑、Flash 做并行手脚」，演示 10 个 Flash 子 Agent 使 Blender 工程 3.5h→1.8h、token −65%；"
                "官方自述三局限：回答易过长（雷霆大回复）、Max 档易过度思考、会越界读文件；适配昇腾 950DT 与平头哥真武 890。",
     "tags": "moonshot,kimi-k3.2-flash,release,benchmark"},
    {"platform": "docs", "url": "https://platform.kimi.com/docs/pricing/chat",
     "title": "Kimi 开放平台定价页（12-23 实读）：kimi-k3.2-flash ¥2 / ¥8 / 缓存读 ¥0.04",
     "excerpt": "kimi-k3.2-flash：输入 ¥2.00 / 输出 ¥8.00 / 缓存命中 ¥0.04 / 缓存写入(5min) ¥2.00 / (1h) ¥4.00 每百万 token；"
                "kimi-k3.1-pro 仍 ¥13 / ¥68 / ¥1.30；页头模型列表已含 K3.2 Flash，但截至 12-23 开放平台尚未开放调用（官方称未来几周）。",
     "tags": "moonshot,kimi-k3.2-flash,pricing,verified"},
    {"platform": "benchmark", "url": "https://artificialanalysis.ai/models/kimi-k3-2-flash",
     "title": "Artificial Analysis：Kimi K3.2 Flash 智能指数 v5.1 max 42.86",
     "excerpt": "AA 模型页（12-23 实读）：Kimi K3.2 Flash（max，唯一档位）Intelligence Index v5.1 42.86，每任务成本 $1.5425；"
                "AA-Briefcase 1747 Elo 约与 GPT-6.3 Astra（1750）持平；每任务输出 27.7 万 token（K3.1 Pro 的 3.4 倍）；"
                "AA 指出权重尚未发布、许可以后公布。",
     "tags": "moonshot,kimi-k3.2-flash,benchmark,AA"},
    {"platform": "news", "url": "https://www.ithome.com/1/046/186.htm",
     "title": "IT之家：Kimi K3.2 Flash AA 智能指数 43 分追平 K3.1 Pro，词元消耗 3.4 倍",
     "excerpt": "AA 数据：Kimi K3.2 Flash（max）43 分与 K3.1 Pro 持平、与 MiniMax-M4 相当、比 DeepSeek V4.1 Flash 1214 高 5 分；"
                "AA-Briefcase 1747 ≈ GPT-6.3 Astra 1750、GDP.pdf 49%；FrontierPhysics 翻倍至 10%、FrontierCode-AA 2.0 升 5 点至 30%；"
                "每任务平均输出 27.7 万 token 为 K3.1 Pro 的 3.4 倍、属 v5.1 评测最高之列。",
     "tags": "moonshot,kimi-k3.2-flash,benchmark,AA"},
    {"platform": "news", "url": "https://www.ithome.com/1/045/233.htm",
     "title": "IT之家：腾讯混元 Hy4.1 flash 开放公测（12-21）——无参数、无评测、无 API 价",
     "excerpt": "腾讯混元 12-21 宣布轻量模型 Hy4.1 flash 完成研发并开放公测申请（截止 12-22 12:00，按报名顺序开白名单），"
                "称日常办公相比 Hy4 flash 显著提升、以 Hy4 的 1/12 成本略好于 Hy4；WorkBuddy 内显示为「Hy4 flash dev」；"
                "参数规模、评测数据与 API 定价均未公布 → 只记档。",
     "tags": "tencent,hy4.1-flash,beta,release"},
    {"platform": "news", "url": "https://news.qq.com/rain/a/20261222A0C5J600",
     "title": "AI 日报 12-22：Kimi K3.2 Flash / 腾讯 Hy4.1 flash 公测 / DeepSeek 或推 C 端付费",
     "excerpt": "12-22 汇总：月之暗面首款 Flash 模型 Kimi K3.2 Flash（1M 上下文、¥2/¥8、缓存 ¥0.04、适配昇腾 950DT）；"
                "腾讯混元 Hy4.1 flash 开放公测（1/12 成本略好于 Hy4）；腾讯混元同日发布 Hy World 3（文字/参考图/全景图→可自由切换视角的三维场景，8K 全景先生成）；"
                "DeepSeek 传闻将推 C 端按量付费；Meta Muse Network 上线。",
     "tags": "moonshot,tencent,deepseek,daily"},
    {"platform": "news", "url": "https://tidenews.com.cn/news.html?cnl=SOHU&id=3329346",
     "title": "阿里开源 Qwen-Image-Layered（12-22）：图层级图像生成，魔搭/HF 开源",
     "excerpt": "阿里千问 12-22 开源图像模型 Qwen-Image-Layered（RGBA-VAE + VLD-MMDiT + 图层级 3D 位置编码），"
                "把图片拆成可独立编辑的图层；已在魔搭社区与 Hugging Face 开源可免费商用 → 图像支线，只记档。",
     "tags": "alibaba,qwen-image-layered,image,open-weights"},
    {"platform": "news", "url": "https://techbytes.app/posts/how-we-got-gemini-back-to-the-frontier",
     "title": "Google DeepMind 12-22 复盘文：Helium 默认档追平 Hydrogen 最高档、Titanium 经 Fairwind Beacon 限伙伴",
     "excerpt": "Gemini 后训练 VP Melvin Johnson 问答（12-22）：Helium 默认思考档匹配 Hydrogen 最高智能分且输出 token 少 40%+，"
                "内部编码测试 medium 档估算成本降 20–30%；Neon 较 Carbon 少 43% under-service、misaligned 行动率 0.09%；"
                "Gemini Titanium（网络安全前沿模型）仅经 Fairwind Beacon 向获批伙伴开放；Helium 现为 Gemini App 新 Agent 默认模型。"
                "（叙事文，无新模型、无新价格）",
     "tags": "google,gemini-helium,gemini-titanium,post-training"},
    {"platform": "news", "url": "https://www.sfccn.com/2026/12-23/3NMDE0MDdfMjM0NzY3NA.html",
     "title": "21 世纪经济报道（12-23）：腾讯混元发布 Hy World 3、Kimi K3.2 Flash 发布",
     "excerpt": "腾讯混元 Hy World 3：输入文字/单张或多张参考图/全景图生成可自由切换视角的三维场景，可借智能体拆分场景组件、替换 3D 资产、单物体编辑（Blender 中调整）；"
                "已公布在线体验入口 → 3D 支线只记档。同文确认 Kimi K3.2 Flash 价格 ¥2/¥8/¥0.04、Coding Bench 74.0、APEX-Agents 76.2。",
     "tags": "tencent,hy-world-3,3d,release"},
    {"platform": "docs", "url": "https://api-docs.deepseek.com/zh-cn/quick_start/pricing",
     "title": "DeepSeek 官方价目页（12-23 实读）：deepseek-flash = V4.1-Flash-1214，¥2/¥0.04/¥8 未变",
     "excerpt": "deepseek-flash（现为 DeepSeek-V4.1-Flash-1214）与 deepseek-v4-pro（V4-Pro-0813）：输入 2 元 / 9 元，缓存 0.04 / 0.3，"
                "空闲输出 4 / 13.5 元，高峰输出 8 / 27.0 元，1M 上下文、最大输出 384K；旧名 deepseek-v4-flash / -vision-exp 仍可调用并路由至 1214。",
     "tags": "deepseek,pricing,verified"},
    {"platform": "docs", "url": "https://docs.x.ai/docs/models",
     "title": "xAI 文档（12-23 实读）：旗舰仍为 grok-4.7，Grok 4.8 未发布",
     "excerpt": "xAI 模型页仍将 grok-4.7 列为 Latest / 旗舰模型，无 grok-4.8 条目；马斯克 12-18 推文称 1.7T 的 Grok 4.8「下周」发布（本周 12-21~27 内）、"
                "Grok 4.9（1.8T looped）约 3–4 周后、3.6T looped 平安夜开训 —— 均未落地。",
     "tags": "xai,grok-4.7,grok-4.8,pricing"},
    {"platform": "docs", "url": "https://ai.google.dev/gemini-api/docs/pricing",
     "title": "Google Gemini API 定价页（12-23 实读）：3.8 Flash 仍 $0.75/$3.75（促销至 12-31）",
     "excerpt": "Gemini 3.8 Flash 输入仍 $0.75 / 输出 $3.75（页面注明 2026-12-31 到期、2027-01-01 起 $1.50/$7.50）；"
                "Gemini Helium 段落存在（$1.50/$7.50、缓存 $0.075）；未见新价格调整。",
     "tags": "google,pricing,verified"},
    {"platform": "leaderboard", "url": "https://llm-stats.com/leaderboards/llm-leaderboard",
     "title": "llm-stats 全量榜（12-23 构建 2026-12-23T05:57:35）：485 条，Opus 5.6 登顶",
     "excerpt": "三次 cachebuster 抓取：a 份 474 条=与 12-20 板逐值相同（12-21 构建，丢弃）；b/c 两份均为 485 条且解析结果逐字段一致（12-23T05:57 构建）。"
                "新增 11 条：#1 Claude Opus 5.6 59.97、#3 GPT-Ada 57.77（无价）、#7 Claude Sonnet 5.6 55.60、#13 GPT-6.2 Cyber 52.35、"
                "#21 Gemini Helium 50.08、#86 Muse Glimmer 1.5 (30B) 40.46、#460 GPT-6.3 Astra Law（无分）；另 4 条库外。"
                "在库模型四维普遍下移 0.2~2.6（GPT-6.3 Astra、Gemini 4 Neon、GPT-6.2 Astra 跌幅最大）。",
     "tags": "llm-stats,leaderboard,12-23,board"},
]
have_url = {s.get("url"): s for s in b["sources"]}
added_src = 0
for s in NEW_SOURCES:
    old = have_url.get(s["url"])
    if old is not None:
        old.update({"captured_at": TODAY, **s})
        continue
    b["sources"].append({"captured_at": TODAY, **s})
    have_url[s["url"]] = s
    added_src += 1

# ============================================================ 5. community signals (bilibili)
SIGNALS = [
    ("claude-opus-5-6", "BV1M4UyzVE7m", "T8star-Aix", 8093, "mixed",
     "Opus 5.6 / Sonnet 5.6 / GPT-6.3 Astra 三国擂台深度对比（1675 秒）：标题称 Astra 6.3「被吊打」，但评论区对 Opus 5.6 的安全降级争议大。"),
    ("claude-opus-5-6", "BV1VyUSzTEd4", "EspressoOcean", 9, "negative",
     "标题直言「全球第一却被骂拉完了」：Opus 5.6 一碰研究类请求就触发 100% 降级重定向（官方安全护栏的副作用）。"),
    ("claude-opus-5-6", "BV1DTUSzhEAq", "程序员晓刘", 58, "mixed",
     "用 5 亿 Token、5 小时让 Opus 5.6 重现《清明上河图》——长程高 token 消耗演示，单任务成本敏感性高。"),
    ("claude-opus-5-6", "BV1QTUSzhEFz", "MUROTAKEI", 23, "positive",
     "同题对比：让 Opus 5.6、GPT-6.3 Astra 与 Opus 5.5 制作首都高飙车视频，「opus5.6 彻底封神」；视觉/空间生成是官方主打升级点。"),
    ("claude-sonnet-5-6", "BV1mGUmzJEj8", "野码AI", 98, "mixed",
     "Opus 5.6 对决 Sonnet 5.6，同题 30 轮全程录屏（做游戏、修 Bug、脏数据报表、限字写诗、最短路线；Claude Code 中等思考强度按标价计费）：「贵的那个没赢」。"),
    ("claude-sonnet-5-6", "BV1JfUCzaEtT", "闲人与杂谈", 61, "positive",
     "「便宜一半竟能反超？」Sonnet 5.6 vs Opus 5.6 极限实测：结论是多数场景不必多花那笔钱。"),
    ("gpt-ada", "BV1nCU2zgEYn", "算法一只狗", 87, "mixed",
     "拆官方 Demo：仅凭文字规格设计 64 位乱序 RISC-V 核（最高档 90% 达标、5.0× 参考核）、GPU kernel 省硬件账单、机器人取花瓶/弹琴、FrontierMath Erdős 25/68；"
     "提醒多数 benchmark 为 OpenAI 自评、尚无独立复现，部分演示来自 Voyager 候选模型而非本体。"),
    ("gpt-ada", "BV1pDUrzFE71", "纸船映月星", 24, "mixed",
     "外网 Higgsfield 整夜实测中配：原生视频理解、纯代码做游戏/VFX（20 万根发丝）、Blender 短片对比 GPT-6.3 Astra / Fable 5.2、MP4 反解 21 场景 457 图层 AE 工程；"
     "属作者演示/宣传性质，非第三方独立评测。"),
    ("gpt-6.2-cyber", "BV1z8USz1Ej4", "拉面漫画", 46, "positive",
     "GPT-6.2 Cyber 拆解：无源码直接扫描二进制/固件挖洞打补丁（Scan What You Ship），ExploitBench Plus 82.7% 断层领先 Gemini Titanium 63.5% 与 Mythos 5.2 36.5%；Daybreak 红蓝分层管控。"),
    ("kimi-k3.2-flash", "BV1qrU6z7EgA", "云泊飘", 16138, "mixed",
     "K3.2 Flash 对比 DeepSeek V4.1 Flash 1214：官方 33 项赢 29 项、AA 43 vs 38 领先；但从峰谷定价、开放度、思考耗时（277K token/任务、话痨）和真实口碑看是「另一幅画面」。"),
    ("kimi-k3.2-flash", "BV1wLSKzcEot", "Icyの狼", 5169, "mixed",
     "「国模第一 flash 移位，斩杀 deepseek v4.1f 1214 了么」：价格与 DS 高峰价持平、无闲时半价，官方数据一览；对比 1214 的官方跑分优势需打折看。"),
    ("kimi-k3.2-flash", "BV1ZcUkzpExD", "一只childe", 235, "positive",
     "AI 日报：Kimi K3.2 Flash 发布——输出价降 88%（¥8 vs K3.1 Pro ¥68）、缓存 ¥0.04，适配昇腾 950DT；API 与权重待开放。"),
    ("kimi-k3.2-flash", "BV11NUCzBEab", "沧海寻游", 440, "mixed",
     "价格与 DeepSeek 高峰档相同但 AA 评分更高、且原生支持视频输入；缺点是 API 还没开、权重未放。"),
    ("gemini-helium", "BV1x5UfzmEVa", "模真真-AI消费指南", 5836, "mixed",
     "13 轮费率复测 + 18 场 Helium vs Hydrogen 思考档位对决：后端代码三档 Helium 全线更快更省（xhigh 思考省 43.5%、耗时少 30%）；"
     "但 21 文件办公题 Hydrogen 反转更划算（Helium 非思考输出多 61%~85%、总输出反超 33%~56%）→ 代码 Yes、办公 No。"),
    ("muse-glimmer-1-5", "BV1iMUyzxEhK", "赛博画师GZT", 759, "negative",
     "Muse-Glimmer-1.5-30B 实测：稠密模型要万元级大显存，智能水平与低端显卡跑 MoE 差不多，性价比极低。"),
    ("muse-glimmer-1-5", "BV1K4UyzVEeJ", "Nicksxs", 684, "mixed",
     "RTX 5060 Ti 16GB 跑 30B/35B 开源双雄：调对两个参数提速 97%，Muse 四题 100 分 vs Qwen4 飙到 40 tok/s。"),
]
have_ref = {(s.get("model_id"), s.get("ref_id")) for s in b["community_signals"]}
added_sig = 0
for mid, bvid, author, views, senti, quote in SIGNALS:
    if (mid, bvid) in have_ref:
        continue
    b["community_signals"].append({
        "model_id": mid, "platform": "bilibili", "ref_id": bvid, "author": author,
        "engagement": views, "sentiment": senti, "quote": quote,
        "url": "https://www.bilibili.com/video/" + bvid, "captured_at": TODAY})
    added_sig += 1

# ============================================================ 6. meta
META_TAG = (
    "2026-12-23 增量：① llm-stats 12-23 板（485 条，构建戳 2026-12-23T05:57:35；三份 cachebuster 中 a 份为 12-21 旧板丢弃）"
    "在库 61 个模型四维整组替换为 2026-12-23 板（普遍下移 0.2~2.6）；"
    "② 入池 5 个（境内外同一标准）：Claude Opus 5.6（12-21，$4/$20，llm-stats #1，AA max 64.82）、Claude Sonnet 5.6（12-21，$2/$10，#7，AA 59.14）、"
    "GPT-6.2 Cyber（12-21，$40/$200 安全专用，#13）、GPT-Ada（12-21，Voyager 邀请制，#3，无公开定价→有分无价）、"
    "Kimi K3.2 Flash（12-22，¥2/¥8/¥0.04，AA 42.86，llm-stats 未收录→待评级）；gemini-helium / muse-glimmer-1-5 获 llm-stats 收录转正排名；"
    "③ is_latest 置 0：claude-opus-5-5、claude-sonnet-5-5；④ 只记档：腾讯 Hy4.1 flash 公测、Hy World 3、Qwen-Image-Layered、Muse Network、Gemini Titanium、GPT-6.3 Astra Law；"
    "⑤ 14 家标准输出价零变动。"
)
if META_TAG not in (b["_meta"].get("note") or ""):
    b["_meta"]["note"] = (b["_meta"].get("note") or "") + "\n" + META_TAG
b["_meta"]["captured_at"] = TODAY
b["_meta"]["last_updated"] = TODAY

json.dump(b, open(BASE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("models +%d -> %d" % (added_models, len(b["models"])))
print("prices +%d -> %d" % (added_price, len(b["prices"])))
print("benchmarks +%d -> %d (llm-stats refreshed for %d models)" % (added_bench, len(b["benchmarks"]), len(REFRESHED)))
print("sources +%d -> %d" % (added_src, len(b["sources"])))
print("signals +%d -> %d" % (added_sig, len(b["community_signals"])))
