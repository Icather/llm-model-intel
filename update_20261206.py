# -*- coding: utf-8 -*-
"""2026-12-06 daily update (window 12/02 -> 12/06).

Findings:
  1. llm-stats board HAS MOVED. 3 cachebusters: 2 identical (822,404B, build
     stamp 2026-12-05T20:30:54) + 1 older (816,717B, 12-04). Parsed 462 rows
     (was 456): 43 tracked models changed on all four indices (TrueSkill
     recalibration, max |d| = 0.63), +6 new entries, -0. Whole-group
     replacement on board_date 2026-12-06.
  2. TWO new models from tracked vendors (both scored + priced -> in pool):
     - MiniMax M4 (12-03, 2.74T/66B, CN Y5/Y20/Y0.3, INTL $0.8/$3.1)
     - Qwen4-35B-A3B (12-04, Apache-2.0, 35B/3B, CN Y0.4/Y2.4/Y0.02)
  3. GLM-5.4 official Model API opened 2026-12-02 -> official price
     Y8 in / Y2 cache / Y28 out (same as GLM-5.3). Trae-channel estimate
     replaced. Still no llm-stats index (present as #437 with nulls) but AA
     has it: Intelligence Index 41.68 at max effort, $5.08 per task.
  4. Out of pool / record only: Amazon Ergo 1.0 (12-01, already noted 12/02),
     Google MedGemma 2 26B-A4B / E4B (12-03..05, medical vertical, no price),
     Claude Mythos Preview (still unreleased, no price), Muse Wonder Full
     (duplicate entries, no price), LongCat-2.5 (Meituan, vendor 15).
  5. Anthropic repriced plans: Pro $20 / Max $100 / Ultra $200 (new tier).
     API list prices unchanged -> plan_equiv rebase recorded as pending.
  6. vals.ai SWE-bench Verified is ARCHIVED (9/1/2026 board frozen).
"""
import json
import os
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "baseline.json")
DB = os.path.join(HERE, "llm_intel.db")
TODAY = "2026-12-06"

b = json.load(open(BASE, encoding="utf-8"))
models = {m["id"]: m for m in b["models"]}

# ============================================================ 1. new models
NEW_MODELS = [
    {
        "id": "minimax-m4",
        "vendor_id": "minimax",
        "name": "MiniMax M4",
        "generation": "M4",
        "tier": "flagship",
        "release_date": "2026-12-03",
        "release_precision": "day",
        "total_params_b": 2740,
        "active_params_b": 66,
        "arch": "MoE + MiniMax Sparse Attention 2 (MSA2) + MFlashKV，原生多模态",
        "context_in": 1000000,
        "context_out": None,
        "multimodal_in": 1,
        "open_weights": 0,
        "license": "闭源权重（官方称安全评测完成后数周内开放）",
        "is_latest": 1,
        "notes": (
            "🆕 **12-03 晚发布、12-06 入池**：MiniMax 新一代旗舰，**总参 2.74T / 单 token 激活 66B**"
            "（较 6-01 的 M3 参数翻 6 倍余、激活约 3 倍），1M 上下文，原生多模态（文/图/视频入、文出）。"
            "官方称「迄今训练过最智能的模型」，在编程、专业知识、RSI、芯片设计、金融商业、设计（3D/游戏/视频）"
            "与 Computer Use 上达到国内与开源阵营前沿（厂商自报，无独立复现）。"
            "架构关键：**全部 68 个注意力层改用 MSA2 稀疏注意力**，每 token 所需 KV 容量降 4 倍，"
            "预填充/解码吞吐分别提升 4.48× / 8×；**MFlashKV** 把大部分 KV 放 SSD、HBM 只留热点块与索引，"
            "降低对单一高端 GPU 与 HBM 的依赖。国产芯片落点是发布重点：华为昇腾 950DT 与阿里平头哥真武 M890 超节点完成推理部署，"
            "SemiAnalysis 口径在 100 tok/s/用户 下单芯片解码 1589 tok/s，同输出速度下吞吐约为 GB300 上 Kimi K3.1 的 3 倍"
            "（而昇腾 950DT 的 HBM 容量与算力只有 GB300 的 50% 与 13%，属厂商/SemiAnalysis 联合口径）。"
            "**价格（官方 12-03）**：国内 ¥5 入 / ¥20 出 / ¥0.3 缓存读取；海外 $0.80 / $3.10 / $0.05 每百万 token。"
            "**权重未开**：官方称完成内部与第三方安全评测后「数周内」开放 → open_weights=0，开放后须复核改 1。"
            "第三方分：llm-stats 12-05 板首发即 **#77（41.67 / 41.24 / 29.65 / 28.08）**；"
            "AA 智能指数 **46.7（max 档）**、单任务成本 $1.74。"
            "⚠️ 库内 `minimax-m3` 旗舰位由本行接替（is_latest→0）。"
        ),
    },
    {
        "id": "qwen4-35b-a3b",
        "vendor_id": "alibaba",
        "name": "Qwen4-35B-A3B",
        "generation": "4",
        "tier": "lite",
        "release_date": "2026-12-04",
        "release_precision": "day",
        "total_params_b": 35,
        "active_params_b": 3,
        "arch": "MoE（线性注意力 + 稀疏注意力混合，Qwen4 架构）+ 视觉编码器",
        "context_in": 983000,
        "context_out": 65536,
        "multimodal_in": 1,
        "open_weights": 1,
        "license": "Apache-2.0",
        "is_latest": 1,
        "notes": (
            "🆕 **12-04 发布、12-06 入池**：Qwen4 系列**首个开源权重模型**，与旗舰 Qwen4-Max 同代架构同训练方法"
            "（但放出的是 35B-A3B 而非 Max 权重）。**总参约 350 亿 / 每步激活约 30 亿**（官方；"
            "Hugging Face 合作博文写作激活约 38 亿，另计约 205 亿 n-gram 嵌入参数、合计约 560 亿，"
            "并附约 20 亿多 token 预测参数）。原生 1M 上下文（API 侧 983K）、最大输出约 65.5K，"
            "文本+图像+视频输入、文本输出；Qwen4 采用**线性注意力与稀疏注意力混合**设计以压低长序列缓存。"
            "官方定位：**优于稠密的 Qwen3.8-27B，并以约 1/3 体量接近 Qwen3.8-Flash-Next**，"
            "强化面向专业任务的智能体能力（长文档分析、企业知识库、端侧部署），量化后单卡可跑。"
            "**价格（官方）**：国内 ¥0.4 入 / ¥2.4 出 / 缓存命中 ¥0.02；Qwen Cloud 国际站 $0.06 / $0.36 / $0.003 每百万 token。"
            "AA 口径单任务成本 **$0.55**，约为 Qwen3.8-27B 的 1/6。"
            "权重同步上 Hugging Face / 魔搭（Apache-2.0，可商用），首日适配 Transformers、vLLM、SGLang、"
            "llama.cpp、Ollama、Unsloth、MLX，提供 BF16/FP8/GGUF。"
            "第三方分：llm-stats 12-05 板 **#83（41.27 / 38.65 / 26.68 / 29.25）**；AA 智能指数 24.7（high 档）。"
            "⚠️ 库内 `qwen3.8-27b` 的 lite 位由本行接替（is_latest→0，仍在榜、仍计分）。"
        ),
    },
]

added_models = 0
for m in NEW_MODELS:
    if m["id"] not in models:
        b["models"].append(m)
        models[m["id"]] = m
        added_models += 1

# is_latest flips
for mid in ("minimax-m3", "qwen3.8-27b"):
    if mid in models:
        models[mid]["is_latest"] = 0

# ============================================================ 2. GLM-5.4 official API
G54_TAG = (
    " ｜🔴 **2026-12-06：官方 Model API 已开放（12-02 起），价格转正**：文档新增「迁移至 GLM-5.4」专页与"
    "「GLM-5.4（New）」模型页，**Model Code `glm-5.4`**，1M 上下文 / 128K 最大输出，"
    "强制默认开启深度思考（`thinking={type:'enabled'}`，由 `reasoning_effort` 调档），保留式思考默认开启。"
    "官方 API 定价表实读：**¥8 输入 / ¥2 缓存命中 / ¥28 输出** 每百万 token（缓存存储限时免费），"
    "**与 GLM-5.3 同价** → 库内价格行由火山引擎 Trae 渠道估价（estimated）改为官方 `standard`（verified）。"
    "GLM Coding Plan 侧额度为 GLM-5.3 的 1.5 倍。"
    "第三方分：**llm-stats 已收录条目（#437）但四维仍为 null**；**AA 模型页已有分：智能指数 41.68（max 档）、"
    "单任务成本 $5.08**（同档 Opus 5.5 $10.0、Fable 5.2 $26.5、Gemini 4 Neon $6.44）——"
    "按本库纪律，AA 榜在库内仍是 2026-09-07 的 v4.2 单一板期，**单条 v5 观测不插入旧板**（版本混杂会造出假离群点），"
    "GLM-5.4 继续留「待评级」，AA 分只作选型参考入 notes；AA 整组换版仍挂账。"
    "B 站 12-02~12-06 新实测转向「能干什么」：像素动画 10 分钟成片、一段提示词出 3D 赛车游戏、"
    "国外博主盲测能压 Claude 系列 —— 口碑由「贵而强」转为「泛 Coding 实用」。"
)
g54 = models.get("glm-5.4")
if g54 is not None and "2026-12-06：官方 Model API 已开放" not in (g54.get("notes") or ""):
    g54["notes"] = (g54.get("notes") or "") + G54_TAG

# ============================================================ 3. prices
NEW_PRICES = [
    # MiniMax M4 — official 12-03
    {"model_id": "minimax-m4", "region": "CN", "currency": "CNY", "scenario": "standard",
     "input_per_m": 5.0, "cached_per_m": 0.3, "output_per_m": 20.0,
     "source_url": "https://platform.minimaxi.com/document/price", "captured_at": TODAY},
    {"model_id": "minimax-m4", "region": "INTL", "currency": "USD", "scenario": "standard",
     "input_per_m": 0.8, "cached_per_m": 0.05, "output_per_m": 3.1,
     "source_url": "https://platform.minimaxi.com/document/price", "captured_at": TODAY},
    # Qwen4-35B-A3B — official 12-04
    {"model_id": "qwen4-35b-a3b", "region": "CN", "currency": "CNY", "scenario": "standard",
     "input_per_m": 0.4, "cached_per_m": 0.02, "output_per_m": 2.4,
     "source_url": "https://help.aliyun.com/zh/model-studio/models", "captured_at": TODAY},
    {"model_id": "qwen4-35b-a3b", "region": "INTL", "currency": "USD", "scenario": "standard",
     "input_per_m": 0.06, "cached_per_m": 0.003, "output_per_m": 0.36,
     "source_url": "https://www.alibabacloud.com/help/en/model-studio/pricing", "captured_at": TODAY},
    # GLM-5.4 — official API, replaces the Trae-channel estimate
    {"model_id": "glm-5.4", "region": "CN", "currency": "CNY", "scenario": "standard",
     "input_per_m": 8.0, "cached_per_m": 2.0, "output_per_m": 28.0,
     "source_url": "https://docs.bigmodel.cn/cn/guide/start/pricing", "captured_at": TODAY},
    # MiniMax M3 — fill the missing input/cache cells from the official table (list Y4.20/Y16.80/Y0.84, permanent 50% off)
    {"model_id": "minimax-m3", "region": "CN", "currency": "CNY", "scenario": "standard",
     "input_per_m": 2.10, "cached_per_m": 0.42, "output_per_m": 8.40,
     "source_url": "https://platform.minimaxi.com/document/price", "captured_at": TODAY},
]

# price rows whose identity changed must be deleted first, otherwise they turn
# into zombie rows that keep voting in the price cube.
PRICE_RESET = ["glm-5.4", "minimax-m3", "minimax-m4", "qwen4-35b-a3b"]
con = sqlite3.connect(DB)
cur = con.cursor()
q = ",".join("?" * len(PRICE_RESET))
cur.execute("DELETE FROM prices WHERE model_id IN (%s)" % q, PRICE_RESET)
con.commit()
print("deleted price rows:", cur.rowcount, "for", PRICE_RESET)

b["prices"] = [p for p in b["prices"] if p["model_id"] not in PRICE_RESET]
have_price = {(p["model_id"], p.get("scenario", "standard"), p.get("currency"), p.get("input_per_m")) for p in b["prices"]}
added_price = 0
for p in NEW_PRICES:
    k = (p["model_id"], p["scenario"], p["currency"], p["input_per_m"])
    if k in have_price:
        continue
    b["prices"].append(p)
    have_price.add(k)
    added_price += 1

# ============================================================ 4. llm-stats whole-group replacement
ls_rows = json.load(open(os.path.join(HERE, "_ls_rows_20261206.json"), encoding="utf-8"))
# add the two new models (absent from the builder because they had no DB row yet)
rows = json.load(open(os.path.join(HERE, "_ls_parsed_20261206.json"), encoding="utf-8"))
rank_of = {r["model_id"]: i for i, r in enumerate(rows, 1)}
by_id = {r["model_id"]: r for r in rows}
DIMS = [("llm-stats-Overall", "ts_overall", "index_general", 1),
        ("llm-stats-Reasoning", "ts_reasoning", "index_reasoning", 0),
        ("llm-stats-Coding", "ts_coding", "index_code", 0),
        ("llm-stats-Agent", "ts_agent", "index_agents", 0)]
for mid in ("minimax-m4", "qwen4-35b-a3b"):
    r = by_id[mid]
    for lb, met, fld, ov in DIMS:
        v = r.get(fld)
        if v is None:
            continue
        ls_rows.append({"model_id": mid, "leaderboard": lb, "metric": met, "value": v,
                        "board_date": TODAY, "confidence": "verified", "is_overall": ov,
                        "rank_in_board": rank_of[mid], "n_in_board": len(rows),
                        "source_url": "https://llm-stats.com/leaderboards/llm-leaderboard"})

REFRESHED = sorted({x["model_id"] for x in ls_rows})
b["benchmarks"] = [x for x in b["benchmarks"]
                   if not (str(x["leaderboard"]).startswith("llm-stats") and x["model_id"] in REFRESHED)]
q = ",".join("?" * len(REFRESHED))
cur.execute("DELETE FROM benchmarks WHERE leaderboard LIKE ? AND model_id IN (%s)" % q,
            ("llm-stats-%",) + tuple(REFRESHED))
con.commit()
print("deleted llm-stats rows:", cur.rowcount, "for", len(REFRESHED), "models")
con.close()

have_bench = {(x["model_id"], x["leaderboard"], x["metric"], x.get("board_date")) for x in b["benchmarks"]}
added_bench = 0
for x in ls_rows:
    k = (x["model_id"], x["leaderboard"], x["metric"], x["board_date"])
    if k in have_bench:
        continue
    b["benchmarks"].append(x)
    have_bench.add(k)
    added_bench += 1

# ============================================================ 5. plans (Anthropic repricing)
NEW_PLANS = [
    {"id": "anthropic-claude-pro", "vendor_id": "anthropic", "name": "Claude Pro",
     "price_cny_month": 142.0,
     "quota_desc": "$20/月（年付 $17/月，一次性 $200）；比免费档更高的 5 小时/每周用量；Fable 需另用 usage credits",
     "models_allowed": "[\"claude-sonnet-5-5\",\"claude-haiku-5-5\"]",
     "client_whitelist": "[\"Claude 网页/iOS/Android/桌面\",\"Claude Code\",\"Claude in Chrome\"]",
     "tos_note": "价格不含税；Anthropic 可随时调整",
     "source_url": "https://www.anthropic.com/pricing", "captured_at": TODAY},
    {"id": "anthropic-claude-max", "vendor_id": "anthropic", "name": "Claude Max",
     "price_cny_month": 710.0,
     "quota_desc": "$100/月；每 5 小时与每周 5 倍 Pro 用量；Fable 含在内（至多占用周额度一半）；含 $100/月 API credits（新增）",
     "models_allowed": "[\"claude-fable-5-2\",\"claude-opus-5-5\",\"claude-sonnet-5-5\"]",
     "client_whitelist": "[\"同 Pro\",\"Claude Cowork\",\"Claude Code\"]",
     "tos_note": "2026-12 改版：Max 由 $200 档下调为 $100 档并新增 API credits；高档改叫 Ultra",
     "source_url": "https://www.anthropic.com/pricing", "captured_at": TODAY},
    {"id": "anthropic-claude-ultra", "vendor_id": "anthropic", "name": "Claude Ultra",
     "price_cny_month": 1420.0,
     "quota_desc": "$200/月；Max 全部功能 + 取消 5 小时上限（需已验证账号）+ 每周 10 倍 Pro 用量；含 $200/月 API credits",
     "models_allowed": "[\"claude-fable-5-2\",\"claude-mythos-5-2\",\"claude-opus-5-5\"]",
     "client_whitelist": "[\"同 Max\"]",
     "tos_note": "新档位（2026-12）；「无 5 小时上限」仅对已验证账号生效",
     "source_url": "https://www.anthropic.com/pricing", "captured_at": TODAY},
]
have_plan = {p["id"] for p in b["plans"]}
added_plan = 0
for p in NEW_PLANS:
    if p["id"] in have_plan:
        continue
    b["plans"].append(p)
    added_plan += 1

# ============================================================ 6. sources
NEW_SOURCES = [
    {"platform": "docs", "url": "https://docs.bigmodel.cn/cn/guide/start/pricing",
     "title": "智谱官方 API 定价（12/06 实读）：GLM-5.4 已上价目表 ¥8 / ¥28，缓存命中 ¥2",
     "excerpt": "「最新模型」表逐行：GLM-5.4 1M / 8 / 28 / 缓存存储限时免费 / 缓存命中 2 / 输入模态 图片、视频、文件、文本；"
                "GLM-5.3 同价 8 / 28；GLM-5.3-Flash 0.8 / 2.8；GLM-5.3-FlashX 2 / 7。"
                "→ GLM-5.4 官方 Model API 已开放，价格与 GLM-5.3 齐平，不是溢价档。",
     "tags": "zhipu,pricing,glm-5.4,verified"},
    {"platform": "docs", "url": "https://docs.bigmodel.cn/cn/guide/models/glm-5.4",
     "title": "智谱 GLM-5.4 模型页（New）：Model Code glm-5.4、1M/128K、强制默认深度思考",
     "excerpt": "Model Code：glm-5.4；上下文 1M、最大输出 128K；输入模态 视频/图像/文本/文件；"
                "「强制默认支持深度思考（thinking={type:'enabled'}），由 reasoning_effort 控制思考程度」；"
                "GLM Coding Plan 可用额度为 GLM-5.3 的 1.5 倍；官方称内部 200 个真实编程场景评测中"
                "整体编程体验在参评国产模型中位居前列。另新增「迁移至 GLM-5.4」专页。",
     "tags": "zhipu,glm-5.4,api-ga,spec"},
    {"platform": "docs", "url": "https://platform.minimaxi.com/document/price",
     "title": "MiniMax 官方定价（12/06 实读）：M4 ¥5 / ¥20 / ¥0.3，M3 永久五折后 ¥2.10 / ¥8.40",
     "excerpt": "语言模型表：MiniMax-M4 5.00 / 20.00 / 缓存读取 0.30；MiniMax-M3.1-Flash 1.00 / 4.00 / 0.10；"
                "历史模型：MiniMax-M3 ≤512k 永久五折 4.20→2.10 入、16.80→8.40 出、0.84→0.42 缓存；"
                ">512k 翻倍。页面顶部 banner：「全新旗舰模型 MiniMax M4 发布！」",
     "tags": "minimax,pricing,minimax-m4,verified"},
    {"platform": "news", "url": "https://www.stcn.com/article/detail/4367565.html",
     "title": "MiniMax M4（12-03 晚）发布细节：2.74T/66B、MSA2 稀疏注意力、昇腾 950DT 部署",
     "excerpt": "总参 2.74 万亿、单 token 激活 660 亿、百万上下文；较 M3（6-01）参数翻 6 倍余、激活约 3 倍。"
                "全部 68 个注意力层改用 MSA2，每 token KV 容量降 4 倍、预填充/解码吞吐 +4.48×/+8×；"
                "MFlashKV 把 KV 大部分放 SSD。SemiAnalysis：100 tok/s/用户 下昇腾 950DT 单芯片解码 1589 tok/s，"
                "同速下吞吐约为 GB300 跑 Kimi K3.1 的 3 倍。定价：国内 ¥5/¥20/¥0.3，海外 $0.8/$3.1/$0.05。"
                "权重待安全评测后数周内开放。",
     "tags": "minimax,minimax-m4,spec,chips"},
    {"platform": "news", "url": "https://news.qq.com/rain/a/20261204A0925T00",
     "title": "Qwen4-35B-A3B（12-04）官方口径：35B/3B 开源、¥0.4/¥2.4、单任务成本 1/6",
     "excerpt": "Qwen4 系列首款开源模型，延续 35B-A3B 规格并升级底层架构；API 定价 ¥0.4 入 / ¥2.4 出、"
                "缓存命中 ¥0.02；AA 单任务成本 $0.55（约 ¥3.67），约为 Qwen3.8-27B 的 1/6，也低于 Inkling 2 Mini 的 $0.59。"
                "权重 Apache-2.0，魔搭/HF 同步；SGLang、vLLM、llama.cpp、Ollama、Unsloth、MLX 等首日适配。",
     "tags": "alibaba,qwen4-35b-a3b,open-weights,pricing"},
    {"platform": "news", "url": "https://agipulse.org/e/1161?lang=zh",
     "title": "Qwen4-35B-A3B 规格与定位（12-04 官方帖文 + HF 模型卡）",
     "excerpt": "总参约 350 亿、每步激活约 30 亿，原生 100 万 token 上下文；HF 模型卡另记约 200 亿 n-gram 嵌入参数与"
                "约 20 亿多 token 预测参数（合作博文合计约 560 亿、激活约 38 亿）。带视觉编码器的因果 LM，"
                "文/图/视频入、文出。官方称优于稠密 Qwen3.8-27B、以约 1/3 体量接近 Qwen3.8-Flash-Next；"
                "Qwen Cloud 调用名 qwen4-35b-a3b，$0.06/$0.36。",
     "tags": "alibaba,qwen4-35b-a3b,spec"},
    {"platform": "docs", "url": "https://www.anthropic.com/pricing",
     "title": "Anthropic 订阅改版（12/06 实读）：Pro $20 / Max $100 / Ultra $200 三档，新增 API credits",
     "excerpt": "官方原文：Pro「$20 if billed monthly（年付 $17/月）」；Max「$100 Per month … 5x Pro usage every 5 hours and every week；"
                "Fable included, up to half your weekly limit；$100 a month in API credits (New)」；"
                "Ultra「$200 Per month … Everything in Max, plus: No 5-hour limit（verified accounts）、10x Pro usage every week、"
                "$200 a month in API credits」。→ API 挂牌价未动，**plan_equiv 折算基准已失效，需按新档位重算（挂账）**。",
     "tags": "anthropic,plans,pricing,verified"},
    {"platform": "docs", "url": "https://www.vals.ai/benchmarks/swebench",
     "title": "vals.ai SWE-bench Verified 已归档（board 冻结在 2026-09-01）",
     "excerpt": "页面顶部原文：「Archived Benchmark — Since performance on this benchmark has saturated, we no longer run this benchmark on new model releases. "
                "Previous results are preserved here for posterity.」榜首仍是 Claude Opus 5 97.00%、DeepSeek V4 Pro 0813 96.40%、GPT-5.6 Sol 96.20%。"
                "→ 该基准已达饱和上限、不再产生新分，后续日更不再期待增量，需换用其他独立评测口径。",
     "tags": "valsai,swebench,archived,methodology"},
    {"platform": "news", "url": "https://www.toast.com.cn/news/2026-12-02-%E5%8D%95%E6%97%A5-100-%E4%B8%87%E4%BA%BF%E8%AF%8D%E5%85%83%E6%B7%B7%E5%85%83-hy4-%E5%88%B7%E6%96%B0%E8%B0%83%E7%94%A8%E7%BA%AA%E5%BD%95-%E8%BE%93%E5%85%A5%E4%BB%B7%E5%8E%8B%E5%88%B0%E6%AF%8F%E7%99%BE%E4%B8%87-05-%E5%85%83",
     "title": "腾讯混元 Hy4 系列单日 100 万亿 token（12-02）：Hy4 flash ¥0.5/¥2 口径不变",
     "excerpt": "12-02 晚官方宣布 Hy4 系列单日 tokens 首破 100 万亿；Hy4 flash 定价 ¥0.5 入 / ¥2 出 / 缓存 ¥0.02，"
                "单任务成本约为 Hy4 的 1/20；两款均已开源并放出 GGUF 量化权重（最小约原版 30%，消费级可跑）。"
                "OpenCode 数据：11-16~30 两周 Hy4 flash 处理 125 万亿 tokens、试用独立用户 16.48 万；限免延至 12-31。",
     "tags": "tencent,hy4,adoption"},
]
have_url = {s.get("url"): s for s in b["sources"]}
added_src = 0
for s in NEW_SOURCES:
    old = have_url.get(s["url"])
    if old is not None:
        old.update({"captured_at": TODAY, **s})   # refresh the excerpt in place
        continue
    b["sources"].append({"captured_at": TODAY, **s})
    have_url[s["url"]] = s
    added_src += 1

# ============================================================ 7. community signals
SIGNALS = [
    ("minimax-m4", "BV1vRCwzxECu", "科技阁", 4003, "positive",
     "M4 六项硬任务实测：3D 建模、SVG 动画、前端页面都能一次到位，「太强了！但只差一步」——"
     "差的这步主要是长任务里偶发的自检失败，改两轮即可。"),
    ("minimax-m4", "BV1uXkYzNE9U", "烟神殿副殿主", 318, "positive",
     "「强到离谱，几乎媲美 Claude Opus 5.5，价格却便宜太多」：同为 1M 上下文，M4 国内 ¥5/¥20 只有 Opus 5.5($4/$20) 的约 1/5 人民币口径。"),
    ("minimax-m4", "BV1oJksz9Eeh", "AI产品老董", 633, "mixed",
     "「1/5 的价格，能打到什么水平」：日常写作与代码够用，但复杂推理与超长文档仍与 Fable 5.2 有清晰差距；"
     "结论是高频任务换 M4、疑难任务仍留旗舰。"),
    ("minimax-m4", "BV1thCPzSEV6", "XYZ汉化组-Balding", 17, "negative",
     "海外测评转译：M4 编程能力确实是国产最强档，但 **$55 套餐 49 分钟就用光** —— 思考档拉满时 token 消耗极凶。"),
    ("qwen4-35b-a3b", "BV1ccCwzYEP1", "FirePKU", 2031, "positive",
     "KVMem 方案把显存压到 6G 还能跑 256K 上下文（Q4，33~38 tok/s）：「最实用的 Qwen4-35B 部署方案」，A/N 卡通吃。"),
    ("qwen4-35b-a3b", "BV1v7CPzbEgA", "风与物OwO", 10, "positive",
     "双 R9700 实测：12 路并发 1293 tok/s、单流 290 tok/s，性价比极高，适合本地服务化。"),
    ("qwen4-35b-a3b", "BV1fTCPzKE4F", "umRick", 4, "neutral",
     "单卡 RTX PRO 6000 本地推理实测：单卡千二百 tok/s 量级，BF16 全精度下即可用，量化后更适合端侧。"),
    ("glm-5.4", "BV1Ji1YzoEkU", "伍时吉", 193, "positive",
     "用 GLM-5.4 做近 10 分钟像素动画并出成片：Loop 架构在「长程、连续一致」的生产型任务上确实站得住，"
     "对应官方「泛 Coding（视频/3D/机械设计）」定位。"),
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

json.dump(b, open(BASE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("models +%d -> %d" % (added_models, len(b["models"])))
print("prices +%d -> %d" % (added_price, len(b["prices"])))
print("benchmarks +%d -> %d (llm-stats refreshed for %d models)" % (added_bench, len(b["benchmarks"]), len(REFRESHED)))
print("plans +%d -> %d" % (added_plan, len(b["plans"])))
print("sources +%d -> %d" % (added_src, len(b["sources"])))
print("signals +%d -> %d" % (added_sig, len(b["community_signals"])))
