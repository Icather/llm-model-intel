# -*- coding: utf-8 -*-
"""2026-12-30 daily update (window 12/27 -> 12/30, 3 days).

Findings:
  1. llm-stats board 2026-12-30 (build 2026-12-29T20:31Z, 491 rows, +4: kimi-k3.2-flash
     now scored #32, hy4.1-flash listed unscored, ling-3.3-flash + nemotron dory outside pool)
     -> whole-group replacement, board_date 2026-12-30.
  2. tokenews/explorer.json refreshed (siteUpdatedAt 2026-12-28): 4 boards snapshot 12-28,
     in-pool values 0 changed on all 9 boards -> whole-group replace (dates only).
     Subscription points: only third-party opencode_go changed -> ignored; official d unchanged.
  3. Kimi K3.2 Flash officially opened on Kimi API 12-29: $0.30 in / $0.006 cached / $1.20 out
     (CNY already in DB: ¥2/¥0.04/¥8) -> add INTL/USD standard price row.
  4. Record only: Claude Fable 5 #1 Senior SWE-bench (12-29); GPT-6.3 Astra #1 on two Arena
     boards (12-28); Ling-3.3-flash open weights (Ant, outside pool); Meta Stem Fission audio
     separation (outside LLM scope); Google Gemini 4 cache-write 1.25x from 2027-01-12;
     Gemini Carbon/Neon cryptanalysis safeguards update; DeepSeek V4.1 Flash trained on Ascend.
  5. Gemini 3.8 Flash promo ends 2026-12-31 (price unchanged today).
"""
import json
import os
import re
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
BASE = "baseline.json"
DB = "llm_intel.db"
TODAY = "2026-12-30"

b = json.load(open(BASE, encoding="utf-8"))
models = {m["id"]: m for m in b["models"]}
con = sqlite3.connect(DB)
cur = con.cursor()

# ============================================================ 1. notes / flags
NOTE_TAGS = [
    ("kimi-k3.2-flash",
     "2026-12-30：12-29 Kimi API 正式开放（$0.30 入 / $0.006 缓存读 / $1.20 出；国内 ¥2/¥0.04/¥8 未变，模型 ID kimi-k3.2-flash，默认 max 思考档、可调 reasoning_effort）；llm-stats 12-30 板首次收录四维 47.69/47.72/24.30/32.89（#32），结束待评级",
     {}),
    ("hy4.1-flash",
     "2026-12-30：llm-stats 12-30 板已列条目（Tencent，2026-12-24）但四维仍为 null（未评分）；AA 亦未收录 → 仍待评级",
     {}),
    ("gemini-3-8-flash",
     "2026-12-30：促销仍 $0.75/$3.75（官方页写明「through December 31, 2026」），2027-01-01 起回 $1.50/$7.50；另 Google 公告 2027-01-12 起所有 Gemini 4 模型 cache write 按基准输入价 1.25 倍计费（默认 5 分钟 TTL 享 95% 读取折扣）",
     {}),
    ("gpt-6.3-astra",
     "2026-12-30：12-28 登顶两块 Arena 榜（Arena 榜单事件，不改本行库内分）；Claude Fable 5 12-29 以 34.6% 居 Senior SWE-bench 首位（第三方榜，未入本库，不改分）",
     {}),
]
for mid, tag, flds in NOTE_TAGS:
    m = models.get(mid)
    if m is None:
        continue
    for k, v in flds.items():
        m[k] = v
    if tag not in (m.get("notes") or ""):
        m["notes"] = (m.get("notes") or "") + " ｜**" + tag + "**。"

# ============================================================ 2. prices
NEW_PRICES = [
    {"model_id": "kimi-k3.2-flash", "region": "INTL", "currency": "USD", "scenario": "standard",
     "input_per_m": 0.30, "cached_per_m": 0.006, "output_per_m": 1.20,
     "source_url": "https://www.kimi.ai/resources/kimi-k3-2-flash-pricing", "captured_at": TODAY},
]
have_price = {(p["model_id"], p.get("scenario", "standard"), p.get("currency"), p.get("region")) for p in b["prices"]}
added_price = 0
for p in NEW_PRICES:
    key = (p["model_id"], p["scenario"], p["currency"], p["region"])
    if key in have_price:
        continue
    b["prices"].append(p)
    have_price.add(key)
    added_price += 1

# ============================================================ 3a. llm-stats whole-group replacement
ls_rows = json.load(open("_ls_rows_20261230.json", encoding="utf-8"))
ls_rows = [x for x in ls_rows if x.get("board_date") == TODAY]
REFRESHED = sorted({x["model_id"] for x in ls_rows})
b["benchmarks"] = [x for x in b["benchmarks"]
                   if not (str(x["leaderboard"]).startswith("llm-stats") and x["model_id"] in REFRESHED)]
q = ",".join("?" * len(REFRESHED))
cur.execute("DELETE FROM benchmarks WHERE leaderboard LIKE ? AND model_id IN (%s)" % q,
            ("llm-stats-%",) + tuple(REFRESHED))
print("deleted llm-stats rows:", cur.rowcount, "for", len(REFRESHED), "models")
b["benchmarks"].extend(ls_rows)

# ============================================================ 3b. 9 explorer boards whole-group replacement
ex = json.load(open("_tokenews_explorer_20261230.json", encoding="utf-8"))
BOARDS = {
    "aa_intelligence_index_v5_1_1": ("AA-v5.1-Intelligence", "intelligence_index", 1),
    "aa_coding_agent_index_v2_1": ("AA-v2.1-CodingAgent", "coding_agent_index", 0),
    "terminal_bench_v4_1": ("TerminalBench-4.1", "tb41_pct", 0),
    "aa_terminal_bench_v4_1": ("AA-TerminalBench-4.1", "aa_tb41_pct", 0),
    "arena_code_current": ("Arena-Code-WebDev", "arena_score", 0),
    "arena_agent_mode_current": ("Arena-Agent-Overall", "net_improvement_pct", 0),
    "open_design_arena_current": ("OpenDesign-Arena", "quality_score", 0),
    "vals_vibe_code_v1_1_1": ("Vals-VibeCode-1.1.1", "vibe_code_pct", 0),
    "vals_programbench_v1": ("Vals-ProgramBench", "raw_pass_pct", 0),
}
cur_boards = set(ex.get("currentBoards") or [])
assert set(BOARDS) <= cur_boards, (cur_boards, set(BOARDS))


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


pool = {norm(r[0]): r[0] for r in cur.execute("select id from models")}
ALIAS = {"ernie-5.5-flash-preview": "ernie-5.5-flash"}


def map_model(slug):
    return ALIAS.get(slug) or pool.get(norm(slug))


by_board = {}
for c in ex["configurations"]:
    if c.get("score") is None:
        continue
    by_board.setdefault(c["board"], []).append(c)

exp_rows = []
print("=== explorer boards ===")
for bk, (lb, metric, ov) in BOARDS.items():
    meta = ex["boards"][bk]
    best = {}
    for r in by_board.get(bk, []):
        m = r["model"]
        if m not in best or r["score"] > best[m]["score"]:
            best[m] = r
    ranked = sorted(best.values(), key=lambda r: -r["score"])
    rank_of = {r["model"]: i + 1 for i, r in enumerate(ranked)}
    hit = 0
    for m, r in best.items():
        mid = map_model(m)
        if not mid:
            continue
        exp_rows.append({
            "model_id": mid, "leaderboard": lb, "metric": metric,
            "value": round(float(r["score"]), 2),
            "is_overall": ov, "rank_in_board": rank_of[m], "n_in_board": len(best),
            "board_date": meta["snapshot"], "confidence": "verified",
            "source_url": meta["url"],
        })
        hit += 1
    print("  %-32s -> %-24s models=%3d in_pool=%2d snapshot=%s" % (bk, lb, len(best), hit, meta["snapshot"]))
new_lbs = [v[0] for v in BOARDS.values()]
b["benchmarks"] = [x for x in b["benchmarks"] if x["leaderboard"] not in new_lbs]
cur.execute("DELETE FROM benchmarks WHERE leaderboard IN (%s)" % ",".join("?" * len(new_lbs)), new_lbs)
print("deleted explorer board rows:", cur.rowcount)
b["benchmarks"].extend(exp_rows)
print("explorer rows inserted:", len(exp_rows))

# ============================================================ 4. sources
NEW_SOURCES = [
    {"platform": "leaderboard", "url": "https://llm-stats.com/leaderboards/llm-leaderboard",
     "title": "llm-stats 全量榜（12-30 板，构建 2026-12-29T20:31Z）：491 条，新增 Kimi K3.2 Flash #32（四维 47.69/47.72/24.30/32.89）",
     "excerpt": "三次 cachebuster：a 份 http 502 丢弃；b/c 两份 862,866B、构建 2026-12-29T20:31:19 / 20:31:16Z、解析逐字段一致（491 条）。"
                "较 12-27 板 +4：Kimi K3.2 Flash（#32，47.69/47.72/24.30/32.89，首次有分）、Hy4.1 flash（列条目未评分）、"
                "Ling 3.3 Flash（#25，48.98，蚂蚁 InclusionAI，库外）、Nemotron Labs Dory 2.0 4B（NVIDIA，库外）；在库 61 模型四维 ±0.01~0.27 微调（GPT-Ada −0.27、GPT-6.2 Cyber −0.24、Opus 5.6 +0.13）。",
     "tags": "llm-stats,leaderboard,12-30,board"},
    {"platform": "leaderboard", "url": "https://tokenews.xyz/data/explorer.json",
     "title": "tokenews / Real API Pricing 数据集（12-30 抓取：siteUpdatedAt 2026-12-28）：4 榜快照升 12-28、在库值零变动",
     "excerpt": "generatedAt 2026-12-02 / siteUpdatedAt 2026-12-28；AA 智能指数 v5.1.1、AA CodingAgent v2.1、AA TerminalBench 4.1、OpenDesign 四榜 snapshot 12-26→12-28，但在库 28/31/32/22 个模型值逐项零变动；"
                "TerminalBench 12-22、Arena Code/Agent 12-23、Vals VibeCode 12-22、ProgramBench 12-21 均不变。订阅 points：仅第三方 opencode_go 三个套餐 hy4-flash→hy4.1-flash 变动（已过滤），官方套餐 d 无变动。",
     "tags": "benchmark,subscription,dataset,real-api-pricing"},
    {"platform": "docs", "url": "https://www.kimi.ai/resources/kimi-k3-2-flash-pricing",
     "title": "Kimi 官方定价页（12-30 实读）：kimi-k3.2-flash 已上线 API，$0.30/$0.006/$1.20",
     "excerpt": "12-29 Kimi API 正式开放 kimi-k3.2-flash：输入 $0.30/1M、缓存命中 $0.006/1M（较输入低 98%）、输出 $1.20/1M，缓存写 5min $0.30 / 1h $0.60；"
                "1M 上下文、原生图片+视频输入；国内站 ¥2.00/¥0.04/¥8.00（缓存写 5min ¥2 / 1h ¥4）同价；模型 ID kimi-k3.2-flash，兼容 OpenAI SDK。",
     "tags": "moonshot,kimi-k3.2-flash,pricing,verified"},
    {"platform": "docs", "url": "https://ai.google.dev/gemini-api/docs/pricing",
     "title": "Google Gemini API 定价页（12-30 实读）：3.8 Flash 仍 $0.75/$3.75 至 12-31；2027-01-12 起 Gemini 4 cache write 1.25× 输入价",
     "excerpt": "Gemini Carbon $4/$0.20/$20、Neon $3/$0.15/$15、Helium $1.50/$0.075/$7.50 未变；"
                "Gemini 3.8 Flash 页内写明 $0.75 through December 31, 2026、$1.50 starting January 1, 2027（输出 $3.75→$7.50）；"
                "页头警告：Starting January 12, 2027, cache writes on all Gemini 4 models cost 1.25x base input rate（默认 5 分钟 TTL 仍享 95% 读取折扣）。",
     "tags": "google,gemini,pricing,verified"},
    {"platform": "docs", "url": "https://platform.kimi.com/docs/pricing/chat",
     "title": "Kimi 开放平台定价页（12-30 实读）：kimi-k3.2-flash ¥2/¥8/缓存 ¥0.04 已列入官方价格表",
     "excerpt": "官方价格表新增 kimi-k3.2-flash 行：输入 ¥2.00 / 输出 ¥8.00 / 缓存命中 ¥0.04（缓存写 5min ¥2 / 1h ¥4），主页横幅「Kimi K3.2 Flash 已正式发布」；"
                "kimi-k3.1-pro ¥13/¥1.3/¥68、kimi-k3 ¥20/¥2/¥100（海外 $3/$0.3/$15 等）未变。",
     "tags": "moonshot,kimi-k3.2-flash,pricing,verified"},
    {"platform": "news", "url": "https://www.aitop100.cn/ai-daily-2026-12-29",
     "title": "AI TOP100（12-29）：Kimi K3.2 Flash 开放 API（1M/多模态、$0.30/$1.20），与 K3.1 Pro 组成「规划者+子代理」",
     "excerpt": "12-29 凌晨 Kimi 正式开放 K3.2 Flash API：1M token 上下文、图像/视频输入、工具调用；官方定位与 K3.1 Pro 分工（Pro 做复杂规划/代码审查、Flash 做并行探索验证），"
                "官方 Blender 场景重建案例 1 个 K3.1 Pro 协调 10 个 K3.2 Flash 子代理，耗时 3.5→1.8 小时、token 省约 65%；默认 max 档、可调 reasoning_effort；官方称易解释过度、需沙箱。",
     "tags": "moonshot,kimi-k3.2-flash,release"},
    {"platform": "news", "url": "https://blog.jiufeng.ai/releases/2026-12",
     "title": "New AI Models — December 2026（12-29 更新）：Kimi K3.2 Flash 开 API、Claude Fable 5 登顶 Senior SWE-bench、GPT-6.3 Astra 登顶两块 Arena 榜",
     "excerpt": "12-29：Kimi K3.2 Flash opens API access at $1.20 per M output tokens；Claude Fable 5 ranks first on Senior SWE-bench at 34.6%；"
                "12-28：GPT-6.3 Astra debuts at No. 1 on two Arena leaderboards；12-27：Ant 开源 Ling-3.3-flash（1M 上下文，库外）。",
     "tags": "leaderboard,anthropic,openai,moonshot"},
    {"platform": "docs", "url": "https://huggingface.co/facebook/stem-fission",
     "title": "HuggingFace facebook/stem-fission（12-30 实读）：Meta 开源音乐分轨模型（MIT，1.03B，非 LLM）",
     "excerpt": "Meta 发布并开源 Stem Fission 音乐源分离模型（v1-Large 1034M / v1-Small 444M / dereverb-v1-Large 909M，MIT 许可，bf16 需 7GB 显存）；"
                "属音频支线、非大语言模型、无 API 价目 → 只记档不入池。",
     "tags": "meta,audio,open-weights,outside-scope"},
    {"platform": "news", "url": "https://www.163.com/tech/article/LF89F17O00098IEO.html",
     "title": "原力灵机 12-28 发布并开源 DM1-Flash 机器人基础模型；腾讯混元 Hypa 具身智能体框架（12-29）",
     "excerpt": "12-28 原力灵机开源通用机器人基础模型 DM1-Flash（5B，官方自评零样本真机成功率 62.92%）；12-29 腾讯混元发布物理世界智能体 Hypa（复用编程智能体框架操控机械臂）；"
                "均属具身/垂类支线，不入池只记档。",
     "tags": "tencent,embodied,outside-scope"},
    {"platform": "docs", "url": "https://api-docs.deepseek.com/quick_start/pricing",
     "title": "DeepSeek 官方价目页（12-30 实读）：deepseek-flash=1214、deepseek-v4-pro 价格未变",
     "excerpt": "MODEL VERSION：DeepSeek-V4.1-Flash-1214（1M 上下文，峰时 $0.30/$1.20、闲时 $0.15/$0.60；缓存命中 $0.006 峰 / $0.003 闲）、"
                "DeepSeek-V4-Pro-0813（峰时 $1.32/$3.96、闲时 $0.66/$1.98）；旧名 still accepted 路由至 1214；12-28 日媒报道 1214 由英伟达 GPU 与昇腾 950DT 联合训练（官方 12-14 更新日志已提）。",
     "tags": "deepseek,pricing,verified"},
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

# ============================================================ 6. community signals
SIGNALS = [
    ("kimi-k3.2-flash", "BV1a92TzGEMu", "王郁的小站", 1705, "mixed",
     "Kimi K3.2 Flash 玩《缺氧》：日程睡 8 小时、种诱人荆棘、盖天堂厕所，4.7 元打出最抽象一局（缺氧大模型排行榜 EP04）。"),
    ("kimi-k3.2-flash", "BV1SE2TzKExP", "9527-某人", 323, "mixed",
     "Kimi K3.2 Flash API 上线：每百万输出 8 元、缓存 0.04 元？"),
    ("kimi-k3.2-flash", "BV1t62KzAEeV", "卡莉Official", 85, "mixed",
     "Kimi K3.2 Flash 默认 max 档「六小时雷霆思考」生成 Three.js 祥子骑自行车（速度慢但成片）。"),
    ("glm-5.4", "BV1Vd2nzEET1", "yanhunqi", 132, "negative",
     "【真机排雷】GLM-5.4 约 1.51TB 权重自部署实测：默认 max 档狂烧 token，改小 bug 也长考，并不省钱。"),
    ("glm-5.4", "BV1mW2uz6EvM", "明月skybook", 23, "positive",
     "HF 热门 Top20：GLM-5.4 开源权重登顶，带动当天开源榜首。"),
    ("glm-5.4", "BV1zj2KzUE4C", "汀丶人工智能", 6, "mixed",
     "智谱 GLM-5.4 754B 权重拆解：28 层双轮复用、门控防爆、约 780GB 部署账本。"),
    ("glm-5.4", "BV1xr2Pz9E6m", "破雪kashi", 99, "mixed",
     "48G 显存挑战 GLM-5.4 本地部署（量化后仍吃力）。"),
    ("hy4.1-flash", "BV1Rm2TzjEAp", "雨季-面向AI编程", 2098, "positive",
     "Strata-0.2.45 史上最大更新：Hy4.1-Flash 全引擎重写。"),
    ("hy4.1-flash", "BV1Hh2NznEag", "九物AI生产力", 2292, "positive",
     "Basalt 0.12.0 更新：Hy4.1 Flash 接入、Qwen4 单卡提速、Nano 长提示修复。"),
    ("hy4.1-flash", "BV1KV2WzyET1", "eddieliugd", 307, "mixed",
     "Hy4.1 Flash vs Kimi K3.2 Flash 横测：Hy4.1 底子扎实，Kimi 把 Flash 档门槛又拉高了。"),
    ("hy4.1-flash", "BV1c61ZzcEYb", "浪味仙味的北冰洋", 79, "mixed",
     "Hy4 托举 DeepSeek V4.1 Flash 1214 够到 GPT-6.3 Astra 门槛？"),
    ("claude-opus-5-6", "BV15h2gzREYy", "望月星逸", 30147, "negative",
     "【AI 十项高难】Claude Opus 5.6：抗压之下失误太多，依旧拒答数学。"),
    ("minimax-m4", "BV1jm1ZzxEXE", "好奇实验室Daily", 12343, "positive",
     "实测 MiniMax M4：3D 游戏、离线桌宠、纯 Rust 录屏全跑通。"),
    ("minimax-m4", "BV1fw2uzRELY", "鲲鹏Talk", 1502, "positive",
     "实测开源 MiniMax Code + M4：几小时干完一套全栈 SaaS。"),
    ("minimax-m4", "BV1zq2EzXEC9", "四月的尾巴_", 88, "mixed",
     "100 万上下文 7 项全过只花 21 美元？MiniMax M4 API 实测。"),
    ("gemini-4-neon", "BV1Bp2MzpEVv", "章鱼总结", 239, "mixed",
     "我实测了 Opus 5.6 vs Sonnet 5.6 vs Astra 6.3 vs Neon 4 四强横评。"),
    ("gemini-4-neon", "BV1p52MzZE7M", "AI-GAME-LAB", 104, "mixed",
     "Opus 5.6 vs Sonnet 5.6 vs Gemini 4 Neon vs ChatGPT 6.3 Astra 实测对照。"),
    ("qwen4-35b-a3b", "BV1bU2czHEcY", "好見小小", 827, "mixed",
     "Qwen4-35B-A3B 十款推理引擎横评（AI Max+ 395 实测）。"),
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

# ============================================================ 7. meta
META_TAG = (
    "2026-12-30 增量：① llm-stats 12-30 板（491 条，构建戳 2026-12-29T20:31Z；a 份 502 丢弃）在库 62 模型四维整组替换（±0.01~0.27 微调）；"
    "新增 Kimi K3.2 Flash #32（47.69/47.72/24.30/32.89，首次有分）、Hy4.1 flash 列条目未评分，另 2 条库外（Ling 3.3 Flash、Nemotron Dory 2.0）；"
    "② tokenews/explorer.json（siteUpdatedAt 12-28）：9 榜整组替换，AA 智能指数/CodingAgent/TerminalBench/OpenDesign 快照 12-26→12-28 但在库值零变动；"
    "订阅官方 points 零变动（仅第三方 opencode_go 改挂 hy4.1-flash）；"
    "③ Kimi K3.2 Flash 12-29 官方 Kimi API 正式开放，补 INTL USD 价 $0.30/$0.006/$1.20（国内 ¥2/¥0.04/¥8 未变）；"
    "④ 只记档：Claude Fable 5 登顶 Senior SWE-bench（12-29）、GPT-6.3 Astra 登顶两块 Arena 榜（12-28）、Ling-3.3-flash 开源（蚂蚁，库外）、"
    "Meta Stem Fission 音频分轨（非 LLM）、腾讯混元 Hypa 具身智能体、原力灵机 DM1-Flash 机器人模型、Google 2027-01-12 起 Gemini 4 cache write 1.25×；"
    "⑤ 14 家标准输出价零变动（Gemini 3.8 Flash 促销 12-31 到期，下轮改价）。"
)
if META_TAG not in (b["_meta"].get("note") or ""):
    b["_meta"]["note"] = (b["_meta"].get("note") or "") + "\n" + META_TAG
b["_meta"]["captured_at"] = TODAY
b["_meta"]["last_updated"] = TODAY

con.commit()
con.close()
json.dump(b, open(BASE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("prices +%d -> %d" % (added_price, len(b["prices"])))
print("benchmarks -> %d" % len(b["benchmarks"]))
print("sources +%d -> %d" % (added_src, len(b["sources"])))
print("signals +%d -> %d" % (added_sig, len(b["community_signals"])))
