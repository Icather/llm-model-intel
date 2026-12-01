# -*- coding: utf-8 -*-
"""2026-12-02 daily update (window 11/29 -> 12/02).

Findings this run:
  1. llm-stats: 3 cachebusters -> 2 identical (812,606 / 812,537B, build stamp
     2026-12-01T20:31), 1 stale (11-23, 812,633B). Parsed 456 rows -> 0 added /
     0 removed / 0 changed vs the 2026-11-22 board. FOURTH consecutive unchanged
     board -> no whole-group replacement, library stays on a single 11/22 board.
  2. PRICE EVENT (the only threshold trigger): Google Gemini 4 Carbon AND
     Gemini 4 Argon introductory pricing expired on 2026-11-30; from 2026-12-01
     standard is $4/$20 per 1M (was $2/$10), cached input $0.20 (was $0.10).
     = +100% on both input and output. Neon ($3/$15) and Hydrogen ($1.50/$7.50)
     unchanged; Argon "Contributor" tier ($1/$5) also unchanged.
  3. No new model from the 14 tracked vendors in the window.
     Out of pool, record only: StepFun Step 5 (12/01, 600B/27B, closed weights),
     Amazon Ergo (12/01, 1.1T open weights, Bedrock $1/$3).
     Sidelined, record only: Qwen-Audio-3.1-Live (realtime speech),
     ByteDance Seed Audio 1.5, Xiaomi-Lens-0 (4B vision grounding/segmentation).
  4. Notes: GLM-5.5 still promised Dec (Zhipu denied the Reuters delay rumor,
     11/26); GLM-5.4 Model API still not open; Anthropic next-gen pretraining
     delayed >=6 weeks; Tencent Hy4 flash free-tier promo extended to 12/31;
     Qwen4-Max output speed 100+ tok/s with price unchanged.
  5. Community signals: fresh Bilibili reviews (GLM-5.4 long-tail, Gemini 4
     Carbon effort ladder).

Idempotent: re-running must not duplicate sources/signals/notes and must not
leave zombie price rows.
"""
import json
import os
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "baseline.json")
DB = os.path.join(HERE, "llm_intel.db")

TODAY = "2026-12-02"

b = json.load(open(BASE, encoding="utf-8"))
models = {m["id"]: m for m in b["models"]}

# ---------------------------------------------------------------- 1. Gemini 4 price step-up
NEW_PRICE = {
    "gemini-4-carbon": (4.0, 0.2, 20.0, 28.4, 142.0, 1.647, 0.082, 8.236),
    "gemini-4-argon": (4.0, 0.2, 20.0, 28.4, 142.0, 1.647, 0.082, 8.236),
}

for mid, (pin, pcache, pout, cin, cout, ein, ecache, eout) in NEW_PRICE.items():
    for p in b["prices"]:
        if p["model_id"] != mid:
            continue
        if p["scenario"] == "standard":
            p["input_per_m"] = pin
            p["cached_per_m"] = pcache
            p["output_per_m"] = pout
            p["source_url"] = "https://ai.google.dev/gemini-api/docs/pricing"
        elif p["scenario"] == "estimated":
            p["input_per_m"] = cin
            p["output_per_m"] = cout
            p["source_url"] = "USD 4/20 @ 7.1（2026-12-01 涨价后）"
        elif p["scenario"] == "plan_equiv":
            p["input_per_m"] = ein
            p["cached_per_m"] = ecache
            p["output_per_m"] = eout

# price identity key includes input/output -> old rows must be deleted or they
# become zombie rows that keep voting in the price cube.
ids = list(NEW_PRICE)
con = sqlite3.connect(DB)
cur = con.cursor()
qmarks = ",".join("?" * len(ids))
cur.execute("DELETE FROM prices WHERE model_id IN (%s)" % qmarks, ids)
con.commit()
print("deleted price rows for:", ids, "->", cur.rowcount)

# ---------------------------------------------------------------- 2. notes
TAG_G4 = (
    " ｜**2026-12-02 价格台阶**：Google 引入期价（$2/$10）**2026-11-30 到期**，"
    "**2026-12-01 起标准档翻倍至 $4 输入 / $20 输出**（缓存输入 $0.10→$0.20，Batch/Flex 同翻倍），"
    "恰好与 Claude Opus 5.5 同价。Neon（$3/$15）与 Hydrogen（$1.50/$7.50）**未变**；"
    "Argon 的 Contributor 档（$1/$5，允许 Google 用数据改进产品）是唯一不涨的例外。"
    "→ 净效果：Carbon 与 Argon **同价不同能**（llm-stats 差 3.8 分、AA 高 9 分），"
    "Argon 的性价比叙事在本日终结，同预算下应直接选 Carbon 或降档到 Neon（便宜 25%）。"
)
for mid in ("gemini-4-carbon", "gemini-4-argon"):
    m = models.get(mid)
    if m is not None and "2026-12-02 价格台阶" not in (m.get("notes") or ""):
        m["notes"] = (m.get("notes") or "") + TAG_G4

TAG_GLM55 = (
    " ｜**2026-12-02 复核**：路透 11-26 称 GLM-5.5（约 3T）因芯片管制 + 蒸馏封堵**推迟到 2027Q1**，"
    "智谱 IR 与高管（杨昊翊）当日否认，**仍定 12 月发布**；高盛调研纪要口径：参数为 GLM-5.4 的 4 倍、"
    "全新架构（Loop Transformer 属过渡设计）、**预训练已完成、后训练收尾**，重点强化复杂编程。"
    "→ 仍属**预告**，未落地不入池；GLM-5.4 的**官方 Model API 至今未开放**（安全评估后），"
    "Z.ai 价目表仍无此行，库内价格仍是火山引擎 Trae 渠道价（estimated）。"
)
g54 = models.get("glm-5.4")
if g54 is not None and "2026-12-02 复核" not in (g54.get("notes") or ""):
    g54["notes"] = (g54.get("notes") or "") + TAG_GLM55

TAG_HY4F = (
    " ｜**2026-12-02**：腾讯 WorkBuddy 侧 **Hy4 flash 限免延期至 12-31**；"
    "官方 Token Hub 的 5 折 promo 行已于 11-30 到期，标准价 ¥0.5/¥0.02/¥2 不变 → 不改价、不动 is_latest。"
)
hy4f = models.get("hy4-flash")
if hy4f is not None and "2026-12-02" not in (hy4f.get("notes") or ""):
    hy4f["notes"] = (hy4f.get("notes") or "") + TAG_HY4F

TAG_QWEN = (
    " ｜**2026-12-02**：官方称 Qwen4-Max API **输出速度提升至 100+ tok/s，价格不变**"
    "（缓存命中输入低至 ¥0.5/百万 tokens）→ 库内价目不动。"
)
q4 = models.get("qwen4-max")
if q4 is not None and "2026-12-02" not in (q4.get("notes") or ""):
    q4["notes"] = (q4.get("notes") or "") + TAG_QWEN

TAG_ERNIE = (
    " ｜**2026-12-02**：千帆限时五折（¥1/¥0.1/¥4）已于 11-30 到期，标准价 ¥2/¥0.2/¥8 不变；"
    "权重已于 11-24/25 以 Apache-2.0 全量放出（HF / ModelScope，含 DSpark 草稿模型）→ open_weights=1 维持。"
)
e55 = models.get("ernie-5.5-flash")
if e55 is not None and "2026-12-02" not in (e55.get("notes") or ""):
    e55["notes"] = (e55.get("notes") or "") + TAG_ERNIE

# ---------------------------------------------------------------- 3. sources
NEW_SOURCES = [
    {
        "platform": "docs",
        "url": "https://ai.google.dev/gemini-api/docs/pricing",
        "title": "Google Gemini API 官方价目（12/02 实读）：Carbon / Argon 标准档自 12-01 起 $4/$20，缓存 $0.20",
        "excerpt": "原文逐字：input「$2.00 through November 30, 2026. $4.00 starting December 1, 2026.」、"
                   "output「$10.00 through November 30, 2026. $20.00 starting December 1, 2026.」、"
                   "context caching「$0.10 → $0.20」。Neon $3/$15、Hydrogen $1.50/$7.50 未变；"
                   "Argon Contributor 档 $1/$5 不涨。另：Gemini 3.8 Flash 现为 $0.75/$3.75 促销价至 12-31，"
                   "2027-01-01 起回到 $1.50/$7.50。",
        "tags": "google,pricing,gemini-4,carbon,argon,verified",
    },
    {
        "platform": "news",
        "url": "https://ainotis.com/n/gemini-4-carbon-and-argon-api-token-prices-double-on-1-december",
        "title": "Gemini 4 Carbon / Argon 涨价一倍（12-01 生效）的逐条溯源",
        "excerpt": "对 Google 官方价目页（含存档副本）逐句引用，确认输入 $2→$4、输出 $10→$20、缓存 $0.10→$0.20，"
                   "Batch/Flex 由 $1/$5 涨到 $2/$10。属**引入期到期**而非临时调价：Carbon 11-10 GA 时即写明 11-30 截止。",
        "tags": "google,pricing,cross-check",
    },
    {
        "platform": "news",
        "url": "https://fluxbbs.com/zhipu-glm-5-5-delay-rumor-denied-20261127",
        "title": "GLM-5.5 延期传闻与智谱辟谣：仍按 12 月发布、约 3T、预训练已完成",
        "excerpt": "路透 11-26 称 GLM-5.5（约 3T）或因芯片管制与蒸馏封堵推迟至 2027Q1，月暗 Kimi 发版间隔或从 6 个月拉长到 12 个月以上；"
                   "智谱高管杨昊翊当晚否认，称 12 月照发。高盛纪要：参数为 GLM-5.4 的 4 倍、全新架构、预训练完成、后训练收尾，"
                   "重点复杂编程。→ **预告，不入池**。",
        "tags": "zhipu,glm-5.5,roadmap,rumor-denied",
    },
    {
        "platform": "news",
        "url": "https://tsnmedia.org/stepfun-step-5",
        "title": "阶跃星辰 Step 5（12-01）API 上线：600B/27B MoE、闭源权重、$1/$2.70",
        "excerpt": "1M 上下文、文本+图像+视频输入、64K 输出；AA 智能指数 40（比 Step 5 Preview +11），单任务成本 $2.53（−36%）。"
                   "**阶跃星辰不在 14 家跟踪厂商内 → 只记档，不建行。**",
        "tags": "out-of-pool,stepfun,step-5",
    },
    {
        "platform": "news",
        "url": "https://aicoreupdates.com/article/amazon-ergo-the-1-1t-open-weight-coding-model-at-1-per-million-tokens",
        "title": "Amazon Ergo（12-01）：1.1T/55B 激活开源权重，Bedrock $1/$3、400+ tok/s（Trainium3）",
        "excerpt": "MXFP4、1M 上下文、128K 输出，Amazon Ergo Open-Weights License（MaaS 年营收 >2000 万美元需另签）。"
                   "官方自报 AI SWE 单任务 14.3 分钟 / $1.41（对比 Opus 5.5 49.9 分钟 / $14.12）——**厂商自测，非独立复现**。"
                   "**Amazon 不在 14 家内 → 只记档。**",
        "tags": "out-of-pool,amazon,ergo",
    },
    {
        "platform": "news",
        "url": "https://daily.jiayutool.cn/",
        "title": "AI 日报 11/30–12/01：Qwen-Audio-3.1-Live、Seed Audio 1.5、Xiaomi-Lens-0、Anthropic 预训练推迟六周",
        "excerpt": "阿里全双工实时语音模型 Qwen-Audio-3.1-Live（边听边说边执行）、字节 Seed Audio 1.5（视频参考/分轨/最长 6 分钟）、"
                   "小米开源 4B 多模态 Xiaomi-Lens-0（定位+分割+VQA）——**三条均为垂类/语音/视觉专用，非通用对话模型 → 不入池**。"
                   "另：Anthropic 将下一代模型预训练**推迟至少六周**，CEO 呼吁为前沿 AI 限速（属日程/政策事件）。",
        "tags": "sidelined,alibaba,bytedance,xiaomi,anthropic",
    },
]
have_url = {s.get("url") for s in b["sources"]}
added_src = 0
for s in NEW_SOURCES:
    if s["url"] not in have_url:
        b["sources"].append({"captured_at": TODAY, **s})
        added_src += 1

# ---------------------------------------------------------------- 4. Bilibili signals
SIGNALS = [
    ("gemini-4-carbon", "BV1z31XzyEyR", "伍斯特饿", 1086, "negative",
     "Gemini 4 Carbon 三档实测（奶蛙bench）：low 档第 5、high 档反而掉到第 19——"
     "推理强度开越高分数越差，配合 12/01 起翻倍到 $4/$20 的定价，性价比进一步恶化。"),
    ("gemini-4-carbon", "BV1Qk14ztEL7", "明立非Mingnify", 2919, "neutral",
     "Gemini 4 三款（Hydrogen / Neon / Carbon）同题三轮实测：先理清 Low/Medium/High/XHigh 档位，"
     "再按轻→重任务跑，结论是 Carbon 只在最难的长任务上值得溢价，日常任务 Neon 更划算。"),
    ("glm-5.4", "BV1Z51uzXEjJ", "openclawai", 129, "mixed",
     "GLM-5.4 九项硬核实测（浏览器 OS / GTA 克隆 / C++ 滑板 / Rust 编辑器 / 3D 建模）："
     "滑板游戏达到 Claude 系列的 85%、明显压过 Qwen4 Max 与 Kimi K3.1 Pro，但「最强开源，不推荐你用」——"
     "订阅用量劝退。"),
    ("glm-5.4", "BV13P1SzXENH", "虾仁月亮", 389, "positive",
     "同题三模型对照（GLM-5.4 / Opus 5.5 / GPT-6.2 Astra）做可逛的 3D 街道：GLM-5.4 完成度接近闭源旗舰，"
     "差距主要在细节打磨与迭代轮数。"),
    ("glm-5.4", "BV1x51Qz9EBe", "HalfAI官方", 149, "positive",
     "一段提示词直接产出可玩的 3D 赛车游戏，Loop 架构在长构建任务上的优势仍然成立。"),
]

have_ref = {(s.get("model_id"), s.get("ref_id")) for s in b["community_signals"]}
added_sig = 0
for mid, bvid, author, views, senti, quote in SIGNALS:
    if (mid, bvid) in have_ref:
        continue
    b["community_signals"].append({
        "model_id": mid,
        "platform": "bilibili",
        "ref_id": bvid,
        "author": author,
        "engagement": views,
        "sentiment": senti,
        "quote": quote,
        "url": "https://www.bilibili.com/video/" + bvid,
        "captured_at": TODAY,
    })
    added_sig += 1

json.dump(b, open(BASE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("sources +%d -> %d" % (added_src, len(b["sources"])))
print("signals +%d -> %d" % (added_sig, len(b["community_signals"])))
print("models %d / prices %d / benchmarks %d" % (len(b["models"]), len(b["prices"]), len(b["benchmarks"])))
