# -*- coding: utf-8 -*-
"""2026-12-27 daily update (window 12/23 -> 12/27, 4 days).

Findings:
  1. llm-stats board 2026-12-27 (build 2026-12-26T20:31Z, 487 rows, +2 Mistral rows)
     -> whole-group replacement, board_date 2026-12-27 (small +/-0.1..0.6 moves).
  2. tokenews/explorer.json refreshed (siteUpdatedAt 2026-12-26): 9 boards re-pulled,
     AA v5.1 index bumped to v5.1.1 key (aa_intelligence_index_v5_1_1), values:
     AA-v5.1-Intelligence 19/28 changed (+0.05..+1.90), AA-TerminalBench 13 changed,
     Arena-Code 55 changed (+2 NEW: opus-5-6, muse-ember), Arena-Agent 50 changed
     (+3 NEW), TerminalBench +2 NEW (opus-5-6, sonnet-5-6); other 4 boards unchanged.
     Whole-group replacement of all 9 boards in baseline + DB.
  3. NEW model into pool (unrated): Tencent Hy4.1 flash (2026-12-24, open weights,
     220B/12B, 1M ctx, same price Y0.5/0.02/2); hy4-flash is_latest -> 0 (Tencent Cloud
     stopped listing Hy4 flash separately; same API name now serves Hy4.1 flash).
  4. GLM-5.4 weights released 2026-12-23 (HF zai-org/GLM-5.4, GLM-5.4 License,
     MaaS > $1B revenue needs Z.AI security review) -> open_weights 1 + license.
  5. Subscription points refreshed: Google Ultra/estimate points updated (Neon Ultra
     20x d 4.78%->2.19%, AI Pro Neon unchanged), Carbon entry d 0.04662->0.04406,
     Helium now has direct AI Pro point -> rebuild subscription_quota.json + plan_equiv
     + task_cost sub_* (only carbon changes numerically).
  6. Notes: kimi-k3.2-flash on OpenRouter 12-25 ($0.30/$1.20) but official platform
     still says not open; gpt-5.6-sol retired from ChatGPT/Codex 12-23 (API unaffected);
     Gemini Helium for cyber 12-23 (restricted); Ling-3.3-flash / Hy4.1 open-weight
     etc.
"""
import json
import os
import re
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
BASE = "baseline.json"
DB = "llm_intel.db"
TODAY = "2026-12-27"

b = json.load(open(BASE, encoding="utf-8"))
models = {m["id"]: m for m in b["models"]}
con = sqlite3.connect(DB)
cur = con.cursor()

# ============================================================ 1. new model
NEW_MODELS = [
    {
        "id": "hy4.1-flash",
        "vendor_id": "tencent",
        "name": "混元 Hy4.1 flash",
        "generation": "4.1",
        "tier": "flash",
        "release_date": "2026-12-24",
        "release_precision": "day",
        "total_params_b": 220.0,
        "active_params_b": 12.0,
        "arch": "MoE 42层（1 稠密 + 41 MoE）· SWA + IndexPool 稀疏注意力 1:3 · LatentMoE · Engram · DFly2.1 投机解码(0.85B)",
        "context_in": 1048576,
        "context_out": None,
        "multimodal_in": 1,
        "open_weights": 1,
        "license": "Tencent Hy License（自定义，非 OSI）",
        "is_latest": 1,
        "notes": (
            "🆕 **12-24 正式发布并开源、12-27 入池（待评级：9 榜与 llm-stats 均未收录）**：腾讯混元 Hy4 flash 的迭代版，定名 Hy4.1 flash，**与上代同价**（¥0.5 入 / ¥0.02 缓存命中 / ¥2 出，每百万 token）。"
            "官方口径：相较 Hy4 flash 提速 25%、总 Token 消耗减少 30%+；OSWorld 2.1 任务成功率 **74.9%**（+6.8pp）；前端 SVG/2D 动画/Code2Img/视觉设计超过 Hy4；"
            "办公侧把 WorkBuddy Harness 引入强化学习训练。规格：约 220B 总参（主干 155.5B + Engram 63.5B + ViT 0.43B + DFly2.1 0.85B）、每 token 激活约 12B（文本 11.3B + 视觉 0.43B）、"
            "1M 上下文、原生图文输入、SWA 与 IndexPool 稀疏注意力 1:3 交错。权重 12-22 上 HF/ModelScope（**Tencent Hy License**，非 OSI），含 INT4/GGUF；"
            "API 同步上腾讯云 TokenHub / OpenRouter / OpenCode，WorkBuddy 限时免费至 2027-01-31。⚠️ 腾讯云 12-26 起不再单列 Hy4 flash，同一调用名现指向 Hy4.1 flash → `hy4-flash` 置 is_latest=0（仍计分）。"
            "无第三方榜分 → 待评级；B 站首批实测口碑分化（办公/前端/生成式演示亮眼，后端长程任务仍吃力）。"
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

# is_latest rollover + note tags
NOTE_TAGS = [
    ("hy4-flash", "2026-12-27：腾讯云 12-26 起不再单列 Hy4 flash，同一调用名现指向 Hy4.1 flash（12-24 发布，同价 ¥0.5/¥0.02/¥2）；本行 is_latest 置 0，仍计分",
     {"is_latest": 0}),
    ("glm-5.4", "2026-12-27：12-23 官方开放权重（HuggingFace zai-org/GLM-5.4，754B/约 32B 激活、MXFP8 约 780GB + INT4），许可为自定义 GLM-5.4 License（MaaS 业务且过去 12 个月合计营收超 10 亿美元须先过 Z.AI 安全审查）；open_weights 0→1",
     {"open_weights": 1, "license": "GLM-5.4 License（自定义，非 OSI）"}),
    ("kimi-k3.2-flash", "2026-12-27：12-25 上架 OpenRouter（$0.30 入 / $1.20 出，1M 上下文，始终开启推理），但 12-27 实读 Kimi 官方定价页仍注明「暂未上线 API 开放平台，如有采购需求请联系销售」、HF 仍无权重组 → 库内沿用官方 CN 定价（¥2/¥8/¥0.04），open_weights 仍记 0",
     {}),
    ("gpt-5.6-sol", "2026-12-27：12-23 起 OpenAI 在 ChatGPT 与 Codex 中退役 GPT-5.6 Sol（API 不受影响）；本行 is_latest 早已为 0，属历史代",
     {}),
    ("gemini-helium", "2026-12-27：12-23 Google 推出网络安全专用 **Gemini Helium for cyber**（Fairwind Program 受限，CWE-Bench v2 修补表现接近 Neon、成本约一半）——受限变体只记档，不改本行分数与价格",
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
    {"model_id": "hy4.1-flash", "region": "CN", "currency": "CNY", "scenario": "standard",
     "input_per_m": 0.5, "cached_per_m": 0.02, "output_per_m": 2.0,
     "source_url": "https://cloud.tencent.com/document/product/1729/104753", "captured_at": TODAY},
]
have_price = {(p["model_id"], p.get("scenario", "standard"), p.get("currency"), p.get("input_per_m")) for p in b["prices"]}
added_price = 0
for p in NEW_PRICES:
    key = (p["model_id"], p["scenario"], p["currency"], p["input_per_m"])
    if key in have_price:
        continue
    b["prices"].append(p)
    have_price.add(key)
    added_price += 1

# ============================================================ 2b. task_cost for hy4.1-flash (est)
tc = json.load(open("task_cost.json", encoding="utf-8"))
if "hy4.1-flash" not in tc["models"]:
    tc["models"]["hy4.1-flash"] = {"cny": 1.039, "usd": 0.1464, "effort": None, "src": "estimated", "est": True}
json.dump(tc, open("task_cost.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ============================================================ 3a. llm-stats whole-group replacement
ls_rows = json.load(open("_ls_rows_20261227.json", encoding="utf-8"))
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
ex = json.load(open("_tokenews_explorer_20261227.json", encoding="utf-8"))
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


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


pool = {norm(r[0]): r[0] for r in cur.execute("select id from models")}
pool[norm("hy4.1-flash")] = "hy4.1-flash"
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

# ============================================================ 4. subscription points refresh
VENDOR_MAP = {"Anthropic": "anthropic", "OpenAI": "openai", "Google": "google"}
THIRD_PARTY = ("cursor", "devin", "droid", "command_code", "opencode", "copilot", "qoder",
               "trae", "zed", "factory", "windsurf", "kilo", "roo", "cline", "amp", "codex")
PLAN_TIER = {
    ("Anthropic", 20.0): ("anthropic-pro", "Claude Pro", "anthropic"),
    ("Anthropic", 100.0): ("anthropic-max", "Claude Max", "anthropic"),
    ("Anthropic", 200.0): ("anthropic-ultra", "Claude Ultra", "anthropic"),
    ("OpenAI", 20.0): ("openai-plus", "ChatGPT Plus", "openai"),
    ("OpenAI", 100.0): ("openai-pro100", "ChatGPT Pro 100", "openai"),
    ("OpenAI", 200.0): ("openai-pro200", "ChatGPT Pro 200", "openai"),
    ("Google", 19.99): ("google-ai-pro", "Google AI Pro", "google"),
    ("Google", 99.99): ("google-ai-ultra5x", "Google AI Ultra 5x", "google"),
    ("Google", 199.99): ("google-ai-ultra20x", "Google AI Ultra 20x", "google"),
}
three = {r[0] for r in cur.execute("select id from models where vendor_id in ('anthropic','openai','google')")}
usd_std = {}
for _p in b["prices"]:
    if _p["model_id"] in three and _p.get("currency") == "USD" and _p.get("scenario") == "standard" and _p.get("region") == "INTL":
        usd_std[_p["model_id"]] = _p

pts = []
for p in ex["points"]:
    if p.get("billing") != "subscription":
        continue
    v = p.get("vendor")
    if v not in VENDOR_MAP:
        continue
    pid = (p.get("plan_id") or "")
    if any(t in pid for t in THIRD_PARTY):
        continue
    fee = float(p.get("price_usd") or 0)
    key = (v, fee)
    if key not in PLAN_TIER:
        continue
    mid = map_model(p.get("model") or "")
    if not mid:
        continue
    yi = float(p.get("monthly_yi") or 0)
    if yi <= 0:
        continue
    d_ = float(p.get("d") or 0)
    if d_ <= 0:
        _lb = float(p.get("list_blended_usd_per_mtok") or 0)
        _real = float(p.get("real_usd_per_mtok") or 0)
        if _lb > 0 and _real > 0:
            d_ = _real / _lb
    if d_ <= 0:
        lp = p.get("list_price") or {}
        try:
            cin, cout, cc = float(lp.get("input")), float(lp.get("output")), float(lp.get("cached"))
            w = (0.90 * cc + 0.095 * cin + 0.005 * cout) if v == "Google" else (0.97 * cc + 0.025 * cin + 0.005 * cout)
            real_ = float(p.get("real_usd_per_mtok") or 0)
            if w > 0 and real_ > 0:
                d_ = real_ / w
        except (TypeError, ValueError):
            pass
    if d_ <= 0:
        us_ = usd_std.get(mid)
        real_ = float(p.get("real_usd_per_mtok") or 0)
        if us_ and real_ > 0:
            _cin = float(us_.get("input_per_m") or 0)
            _cout = float(us_.get("output_per_m") or 0)
            _cc = float(us_.get("cached_per_m") or 0)
            w = (0.90 * _cc + 0.095 * _cin + 0.005 * _cout) if v == "Google" else (0.97 * _cc + 0.025 * _cin + 0.005 * _cout)
            if w > 0:
                d_ = real_ / w
    if d_ <= 0:
        continue
    pts.append({
        "plan_id": PLAN_TIER[key][0], "plan_name": PLAN_TIER[key][1], "vendor_id": PLAN_TIER[key][2],
        "fee_usd": fee, "model_id": mid,
        "monthly_yi": round(yi, 2), "monthly_tokens": int(round(yi * 1e8)),
        "real_usd_per_mtok": round(float(p.get("real_usd_per_mtok") or 0), 5),
        "d": round(d_, 5),
        "confidence": p.get("confidence"), "data_date": p.get("data_date"),
        "workload": p.get("workload"), "plan_ref": pid,
    })

conf_rank = {"high": 3, "medium": 2, "low": 1, None: 0}
bestp = {}
for x in pts:
    k = (x["plan_id"], x["model_id"])
    old = bestp.get(k)
    if old is None or (conf_rank.get(x["confidence"], 0), x["data_date"] or "") > (conf_rank.get(old["confidence"], 0), old["data_date"] or ""):
        bestp[k] = x
pts = sorted(bestp.values(), key=lambda x: (x["vendor_id"], x["plan_id"], x["model_id"]))
entry = {}
for x in pts:
    m = x["model_id"]
    if m not in entry or x["fee_usd"] < entry[m]["fee_usd"]:
        entry[m] = x

VENDOR_DEFAULT = {}
VENDOR_DEFAULT_PICK = {"anthropic": ("anthropic-pro", "claude-opus-5-6"),
                       "openai": ("openai-plus", "gpt-6.2-sol"),
                       "google": ("google-ai-pro", "gemini-4-neon")}
for v, (pid, ref_mid) in VENDOR_DEFAULT_PICK.items():
    cand = [x for x in pts if x["plan_id"] == pid and x["model_id"] == ref_mid and x["d"] > 0]
    if not cand:
        cand = sorted([x for x in pts if x["plan_id"] == pid and x["d"] > 0], key=lambda x: x["d"])[:1]
    if cand:
        VENDOR_DEFAULT[v] = cand[0]

plans_meta = []
for key, (pid, nm, vid) in sorted(PLAN_TIER.items(), key=lambda kv: (kv[0][0], kv[0][1])):
    fees = [x["fee_usd"] for x in pts if x["plan_id"] == pid]
    plans_meta.append({"plan_id": pid, "name": nm, "vendor_id": vid, "fee_usd": key[1],
                       "fee_cny": round(key[1] * 7.1, 2), "n_points": len(fees)})

old_sub = json.load(open("subscription_quota.json", encoding="utf-8"))
old_entry = old_sub.get("entry_plan", {})
sub_doc = {
    "_meta": {
        "captured_at": TODAY,
        "source": "https://tokenews.xyz/data/explorer.json (Real API Pricing, MIT; generatedAt %s, siteUpdatedAt %s)"
                  % (ex.get("generatedAt"), ex.get("siteUpdatedAt")),
        "formula": "真实混合单价 = 订阅价 ÷ 用户实际能用到的月 token；d = 月费 ÷ API等值 = real_usd_per_mtok ÷ list_blended_usd_per_mtok",
        "notes": "token 额度全部为第三方实测/推算（厂商不公布）；monthly_yi 单位为亿 token，含缓存读取。"
                 "confidence: high/medium/low；data_date 为样本日期。entry_plan = 该模型可用套餐中月费最低档。"
                 "2026-12-27 刷新：Google 各档样本更新（Neon Ultra 20x 转为 12-05~12-19 高置信样本、Gemini Helium 新增 AI Pro 直接样本）；Anthropic/OpenAI 无变化。",
        "plans": plans_meta,
    },
    "points": pts,
    "entry_plan": {m: {"plan_id": e["plan_id"], "plan_name": e["plan_name"], "fee_usd": e["fee_usd"],
                       "monthly_yi": e["monthly_yi"], "real_usd_per_mtok": e["real_usd_per_mtok"],
                       "d": e["d"], "confidence": e["confidence"], "data_date": e["data_date"]}
                   for m, e in sorted(entry.items())},
    "vendor_default": {v: {"model_id": x["model_id"], "plan_id": x["plan_id"], "d": x["d"],
                           "real_usd_per_mtok": x["real_usd_per_mtok"], "monthly_yi": x["monthly_yi"]}
                       for v, x in VENDOR_DEFAULT.items()},
}
json.dump(sub_doc, open("subscription_quota.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("=== entry_plan d changes ===")
for m, e in sorted(sub_doc["entry_plan"].items()):
    o = old_entry.get(m)
    if not o or abs(o["d"] - e["d"]) > 1e-9 or o["plan_id"] != e["plan_id"]:
        print("  %-26s %s d %.5f -> %.5f (%s) plan=%s" % (
            m, "NEW" if not o else "CHG", (o or {}).get("d", 0), e["d"], e["confidence"], e["plan_id"]))

new_pe = []
skipped = []
NO_SUBSCRIPTION = {"gpt-6.2-cyber"}
for mid in sorted(three):
    if mid in NO_SUBSCRIPTION:
        continue
    e = entry.get(mid)
    if e and e["d"] > 0:
        d = e["d"]
        src = ("https://tokenews.xyz/data/explorer.json (Real API Pricing) %s: 入门档 %s $%g/月 -> %s 亿 tok/月实测, d=%.4f%%, 置信度 %s)"
               % (e["data_date"], e["plan_name"], e["fee_usd"], e["monthly_yi"], d * 100, e["confidence"]))
    else:
        vd = VENDOR_DEFAULT.get(next(r[0] for r in cur.execute("select vendor_id from models where id=?", (mid,))))
        if not vd:
            skipped.append(mid)
            continue
        d = vd["d"]
        src = ("https://tokenews.xyz/data/explorer.json fallback: 同厂入门档 %s 的 d=%.4f%% (model %s) — 本模型无直接订阅样本"
               % (vd["plan_id"], d * 100, vd["model_id"]))
    s = usd_std.get(mid)
    if not s:
        skipped.append(mid)
        continue
    row = {"model_id": mid, "region": "INTL", "currency": "CNY", "scenario": "plan_equiv",
           "input_per_m": round(s["input_per_m"] * 7.1 * d, 4),
           "output_per_m": round(s["output_per_m"] * 7.1 * d, 4),
           "source_url": src, "captured_at": TODAY}
    if s.get("cached_per_m"):
        row["cached_per_m"] = round(s["cached_per_m"] * 7.1 * d, 4)
    new_pe.append(row)
print("plan_equiv rebuilt for", len(new_pe), "models; skipped", skipped)
b["prices"] = [p for p in b["prices"] if not (p.get("scenario") == "plan_equiv" and p["model_id"] in three)]
b["prices"].extend(new_pe)
cur.execute("DELETE FROM prices WHERE scenario='plan_equiv' AND model_id IN (%s)" % ",".join("?" * len(new_pe)),
            [r["model_id"] for r in new_pe])
print("deleted old plan_equiv rows:", cur.rowcount)

# plans quota text refresh
Q = {
    "anthropic-pro": "每 5 小时/每周双窗口；据 tokenews 实测：Opus 5.6/5.5 约 30.46 亿 tok/月、Sonnet 5.6/5.5 约 38.26 亿 tok/月（含缓存读取，编程负载）",
    "anthropic-max": "5 倍 Pro；Opus 5.6 约 152.3 亿 tok/月、Sonnet 5.6 约 191.3 亿 tok/月、Fable 5.2 约 18.49 亿 tok/月",
    "anthropic-ultra": "10 倍 Pro（取消 5 小时上限）；Opus 5.6 约 304.6 亿 tok/月、Sonnet 5.6 约 382.6 亿 tok/月",
    "openai-plus": "ChatGPT + Codex 共用周配额；GPT-6.2 Sol 约 15.16 亿 tok/月、GPT-6.3 Astra 约 5.73 亿 tok/月、GPT-6.2 Astra 约 1.59 亿 tok/月（推算·低置信）",
    "openai-pro100": "约 10 倍 Plus；GPT-6.2 Sol 约 151.6 亿 tok/月、GPT-6.3 Astra 约 36.4 亿 tok/月",
    "openai-pro200": "约 20 倍 Plus；GPT-6.2 Sol 约 303.2 亿 tok/月、GPT-6.3 Astra 约 76.24 亿 tok/月",
    "google-ai-pro": "5 小时 + 每周上限（分池：Gemini / Flow / Antigravity）；Gemini 4 Neon 约 7.1 亿 tok/月、4 Hydrogen / Helium 约 14.2 亿 tok/月（90% 缓存读取假设）",
    "google-ai-ultra5x": "AI Pro 的 5 倍；Gemini 4 Neon 约 45.8 亿 tok/月（12-05~12-19 高置信）、Carbon/Hydrogen/Helium 约 91.7 亿（推算）",
    "google-ai-ultra20x": "AI Pro 的 20 倍；Gemini 4 Neon 约 184.7 亿 tok/月（12-05~12-19 高置信）、Carbon 约 138.5 亿、Hydrogen/Helium 约 369.4 亿（推算）",
}
plans = {p["id"]: p for p in b["plans"]}
for pm in plans_meta:
    pid = pm["plan_id"]
    row = {
        "id": pid, "vendor_id": pm["vendor_id"], "name": pm["name"],
        "price_cny_month": pm["fee_cny"], "quota_desc": Q.get(pid, ""),
        "models_allowed": json.dumps(sorted({x["model_id"] for x in pts if x["plan_id"] == pid}), ensure_ascii=False),
        "client_whitelist": json.dumps(["Claude Code"] if pm["vendor_id"] == "anthropic" else
                                       (["Codex"] if pm["vendor_id"] == "openai" else ["Antigravity", "Gemini app"]), ensure_ascii=False),
        "tos_note": "厂商不公布 token 额度；此处月 token 为 tokenews/AI Plan Diff 第三方实测推算（confidence 见 subscription_quota.json）",
        "source_url": "https://aiplandiff.com/zh/usage-limits + https://tokenews.xyz/data/explorer.json",
        "captured_at": TODAY,
    }
    plans[pid] = row
b["plans"] = list(plans.values())

# task_cost sub_* refresh
tc = json.load(open("task_cost.json", encoding="utf-8"))
vendor = dict(cur.execute("select id, vendor_id from models"))
vd = sub_doc["vendor_default"]
THREE = {"anthropic", "openai", "google"}
NO_SUB = {"gpt-6.2-cyber"}
sub_changes = []
for mid, t in tc["models"].items():
    v = vendor.get(mid)
    if v not in THREE or mid in NO_SUB:
        continue
    e = entry.get(mid)
    if e and e.get("d", 0) > 0:
        d = e["d"]
        src = "sub-measured:%s(d=%.5f,%s)" % (e["plan_id"], d, e.get("confidence"))
        plan = e["plan_id"]
        yi = e["monthly_yi"]
        fee = e["fee_usd"]
    else:
        f = vd[v]
        d = f["d"]
        src = "sub-vendor-avg:%s(d=%.5f)" % (f["plan_id"], d)
        plan = f["plan_id"]
        yi = f.get("monthly_yi")
        fee = None
    if "sub_d" in t and abs(t["sub_d"] - d) < 1e-6 and t.get("sub_src") == src:
        continue
    oldd = t.get("sub_d")
    sub_d = round(d, 5)
    t["sub_d"] = sub_d
    t["sub_usd"] = round(t["usd"] * sub_d, 5)
    t["sub_cny"] = round(t["cny"] * sub_d, 3)
    t["sub_plan"] = plan
    t["sub_plan_fee_usd"] = fee
    t["sub_monthly_yi"] = yi
    t["sub_src"] = src
    sub_changes.append((mid, oldd, d))
print("task_cost sub_* updated:", sub_changes)
tc["_meta"]["sub_note"] = (
    "2026-12-27 refresh: subscription d values re-pulled from tokenews.xyz/explorer.json (siteUpdatedAt 2026-12-26); "
    "Anthropic/OpenAI unchanged, Google AI Ultra samples updated (Gemini 4 Neon high-confidence 12-05~12-19 sample) and "
    "Gemini Helium now uses a direct AI Pro point. Other vendors stay on the measured/estimated API task cost (cny/usd)."
)
json.dump(tc, open("task_cost.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ============================================================ 5. sources
NEW_SOURCES = [
    {"platform": "docs", "url": "https://huggingface.co/tencent/Hy4.1-flash",
     "title": "HuggingFace tencent/Hy4.1-flash（12-27 实读）：220B/12B 激活、1M 上下文、Tencent Hy License",
     "excerpt": "Hy4.1 flash 权重 12-22 创建（12-24 正式发布并开源）：MoE 42 层（1 稠密 + 41 MoE）、SWA 与 IndexPool 稀疏注意力 1:3 交错、"
                "LatentMoE（3072→1536 维，512 路由专家选 16 + 1 共享）、Engram 63.5B、DFly2.1 0.85B 投机解码；主干 155.5B + Engram 63.5B + ViT 0.43B + DFly2.1 0.85B ≈ 220B；"
                "1,048,576 上下文、原生图文输入；许可 Tencent Hy License（非 OSI）；INT4/GGUF 同步放出。",
     "tags": "tencent,hy4.1-flash,open-weights,license,verified"},
    {"platform": "news", "url": "https://news.qq.com/rain/a/20261224A09UDY00",
     "title": "通信世界（12-24）：腾讯混元 Hy4.1 flash 正式发布并开源——提速 25%、Token 省 30%+、价格不变",
     "excerpt": "12-24 腾讯混元发布并开源 Hy4.1 flash：公测自愿反馈案例相较 Hy4 flash 提速 25%、总 Token 消耗减少 30%+；"
                "OSWorld 2.1 任务成功率 74.9%（+6.8pp）；API 定价维持每百万 token 输入 0.5 元 / 输出 2 元 / 缓存命中 0.02 元；"
                "已接入 WorkBuddy、元宝、ima、企业微信、QQ、腾讯新闻，API 同步上线 TokenHub / OpenRouter / OpenCode；WorkBuddy 限时免费至 2027-01-31。",
     "tags": "tencent,hy4.1-flash,release,pricing"},
    {"platform": "docs", "url": "https://huggingface.co/zai-org/GLM-5.4",
     "title": "HuggingFace zai-org/GLM-5.4（12-27 实读）：754B Loop Transformer 权重开源 + GLM-5.4 License",
     "excerpt": "12-23 官方放权重（282 分片 MXFP8 约 780GB + INT4）：总参约 754B、每 token 激活约 32–40B、1M 上下文、128K 输出、支持图片/视频/文件输入；"
                "GLM-5.4 License（自定义）：允许使用/修改/再分发，但 MaaS 业务且过去 12 个月合计营收超 10 亿美元者须先通过 Z.AI 安全审查。",
     "tags": "zhipu,glm-5.4,open-weights,license,verified"},
    {"platform": "news", "url": "https://www.llm-digest.com/daily/2026-12-25",
     "title": "LLM Digest（12-25）：智谱开放 GLM-5.4 权重并把许可营收门槛降到 10 亿美元；腾讯开源 Hy4.1 Flash",
     "excerpt": "12-23 智谱开源 754B Loop Transformer 旗舰 GLM-5.4 权重并将 MaaS 许可营收门槛降至 $1B；同日/次日腾讯开源 220B Hy4.1 Flash（1M 上下文）；"
                "DeepSeek 开放图像搜索 API（与文本搜索同价）；OpenRouter 出现 GLM-5.4 第三方低价报价（$1.05/$3.30，非官方牌价）。",
     "tags": "zhipu,glm-5.4,tencent,hy4.1-flash,open-weights"},
    {"platform": "docs", "url": "https://platform.kimi.com/docs/pricing/chat",
     "title": "Kimi 开放平台定价页（12-27 实读）：kimi-k3.2-flash 暂未上线 API 开放平台；OpenRouter 12-25 先行 $0.30/$1.20",
     "excerpt": "页面原文：「kimi-k3.2-flash 暂未上线 API 开放平台，如有采购需求，请 联系销售」；K3.1 Pro / K3 定价未变。"
                "12-25 起 OpenRouter 已上架 K3.2 Flash（输入 $0.30 / 输出 $1.20 per M，1M 上下文，始终开启推理、默认最高档），第三方渠道先行。",
     "tags": "moonshot,kimi-k3.2-flash,pricing,verified"},
    {"platform": "news", "url": "https://www.llm-releases.com/embed/latest",
     "title": "LLM Releases（12-25~27）：Kimi K3.2 Flash 上 OpenRouter；OpenAI 12-23 在 ChatGPT/Codex 退役 GPT-5.6 Sol（API 不受影响）",
     "excerpt": "12-25：Kimi K3.2 Flash 经 OpenRouter 提供 API（$0.30/$1.20，1,048,576 上下文）；"
                "12-23：OpenAI 在 ChatGPT 与 Codex 中退役 GPT-5.6 Sol（API 不受影响）；12-24：腾讯 Hy4.1 flash 权重发布（BF16/INT4/GGUF，Tencent Hy License）。",
     "tags": "moonshot,openai,tencent,release"},
    {"platform": "news", "url": "https://www.the-decoder.com/google-gemini-helium-cyber",
     "title": "The Decoder（12-23）：Google 推出网络安全专用 Gemini Helium for cyber（Fairwind Program 受限）",
     "excerpt": "Gemini Helium 的网络安全专用版，面向 Fairwind Program 获批账户；可并行协调多个子智能体，Google 称在 CWE-Bench v2 修补漏洞表现接近更大的 Neon 模型而成本约一半；"
                "属受限安全变体，仅记档（不改 Gemini Helium 库内分数与价格）。",
     "tags": "google,gemini-helium,cyber,release"},
    {"platform": "leaderboard", "url": "https://tokenews.xyz/data/explorer.json",
     "title": "tokenews / Real API Pricing 数据集（12-27 抓取：siteUpdatedAt 2026-12-26）：9 榜更新 + 订阅 points 刷新",
     "excerpt": "generatedAt 2026-12-02 / siteUpdatedAt 2026-12-26；AA 智能指数升为 v5.1.1（快照 12-26）、AA TerminalBench 12-26、Arena Code/Agent 12-23、TerminalBench 12-22、"
                "Vals VibeCode 12-22、ProgramBench 12-21、OpenDesign 12-26、AA CodingAgent 12-26；点的订阅样本：Google Ultra 档更新（Neon 高置信 12-05~12-19），Anthropic/OpenAI 未变。",
     "tags": "benchmark,subscription,dataset,real-api-pricing"},
    {"platform": "leaderboard", "url": "https://llm-stats.com/leaderboards/llm-leaderboard",
     "title": "llm-stats 全量榜（12-27 板，构建 2026-12-26T20:31Z）：487 条，Opus 5.6 仍居首",
     "excerpt": "三次 cachebuster：a 份 838,974B 为 12-21 构建旧页丢弃；b/c 两份 857,212B、构建 2026-12-26T20:31:06/07Z、解析逐字段一致（487 条）。"
                "新增仅 Mistral 5 Flash / Nano 两条（库外）；在库 61 模型四维整体 ±0.1~0.6 微调（GPT-Ada +0.25、Gemini 4 Neon +0.15、Kimi K3.1 Pro −0.30 等）。",
     "tags": "llm-stats,leaderboard,12-27,board"},
    {"platform": "docs", "url": "https://docs.bigmodel.cn/cn/guide/start/pricing",
     "title": "智谱 API 定价页（12-27 实读）：GLM-5.4 ¥8/¥28/缓存 ¥2 未变，GLM-5.5 无条目",
     "excerpt": "GLM-5.4：1M 上下文、输入 8 元 / 输出 28 元 / 缓存命中 2 元（缓存存储限时免费）；GLM-5.3 同价、GLM-5.3-Flash 0.8/2.8/0.23、FlashX 2/7/0.57；页面仍未出现 GLM-5.5。",
     "tags": "zhipu,glm-5.4,pricing,verified"},
    {"platform": "docs", "url": "https://api-docs.deepseek.com/quick_start/pricing",
     "title": "DeepSeek 官方价目页（12-27 实读）：deepseek-flash=1214，$0.30/$1.20 高峰 / $0.15/$0.60 闲时未变",
     "excerpt": "MODEL VERSION：DeepSeek-V4.1-Flash-1214 / DeepSeek-V4-Pro-0813；1M 输入缓存命中 $0.006 高峰（$0.003 闲时）、缓存未命中 $0.30（$0.15）、输出 $1.20（$0.60）；"
                "旧名 v4-flash/v4-flash-vision-exp 仍可调用并路由至 1214；Search API 文本与图像同价 $0.75/千次。",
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
    ("hy4.1-flash", "BV1hsSuzDEuE", "Yushiro_Yukina", 1883, "mixed",
     "【民间版AI十项全能】Hy4.1 Flash：斩杀自家老旗舰？但竞争力依旧不足（High 档、OpenCode、十三道限时题）。"),
    ("hy4.1-flash", "BV1RnS3zwEeG", "泼妇持破斧吃泡芙", 946, "mixed",
     "［后端马拉松v3］Hy4.1 Flash（WorkBuddy）：五套带病后端系统连跑 10.5 小时，省流「好像有点太为难日常办公模型了」。"),
    ("hy4.1-flash", "BV1HnSJzNEBX", "冯爬爬", 48, "mixed",
     "电子斗蛐蛐：DeepSeek-V4.1-Flash vs Hy4.1-Flash 三局两胜，混元明显进步但仍 1:2 惜败大肥鱼。"),
    ("hy4.1-flash", "BV1yRSMz3E6p", "kill雪碧", 176, "mixed",
     "同题 Three.js 单文件动画：dsv4.1flash1214 vs kimi k3.2flash vs hy4.1flash 三家横评。"),
    ("hy4.1-flash", "BV1pWSgz3EUF", "五游网络wy", 189, "negative",
     "「hy4.1flash实测翻车」——负面实测反馈。"),
    ("hy4.1-flash", "BV1igSTzpELm", "爱莉アリアス", 181, "mixed",
     "Token 单价没变，任务账单却不同：对比 Arena 12-23 两张 Task Outcome Index 成本卡，指出新旧样本非配对、不能推断账单必然变化。"),
    ("hy4.1-flash", "BV1F4SgzuEPV", "lupinjia", 80, "positive",
     "搬运 Pro Coder 评测：腾讯开源 Hy4.1 Flash，低成本编程 11 项测试全绿，网页生成/视觉演示亮眼，长 Agent 任务建议搭配更强模型。"),
    ("hy4.1-flash", "BV1MJS5z8Evm", "AI技术投降派", 107, "positive",
     "看懂 Hy4.1 flash：读图、借工具改报销表并生成可点网页，拆解 OSWorld 74.9% 与 220B/12B 激活。"),
    ("hy4.1-flash", "BV1htS3z4Efr", "juzizh阿", 2033, "positive",
     "Strata v0.2.43 原生跑通 Hy4.1-Flash GGUF（NVIDIA/AMD/Apple/Intel Arc 四家），15 卡测速、默认开启 DFly2.1 投机起草。"),
    ("hy4.1-flash", "BV1TtSEz6Emv", "慕寒_Official", 464, "positive",
     "用 Hy4.1 Flash 做 world.execute(me); 代码 MV，展示前端/动画生成能力。"),
    ("hy4.1-flash", "BV1K3SMzrE6b", "TommyFpv", 127, "mixed",
     "Hy4 flash 静默换成 Hy4.1 flash 对比复测：官方价没涨，核对官方提速/OSWorld 口径是否属实。"),
    ("glm-5.4", "BV1KHSxzZE4T", "小透明学AI", 1970, "mixed",
     "24 小时 5 个开源横评：智谱 GLM-5.4（754B/约 32B 激活、1M/128K、MXFP8 约 780GB）与腾讯 Hy4.1 flash、蚂蚁/商汤/面壁同场。"),
    ("glm-5.4", "BV1aBSJzQEYD", "李偏胖", 19, "mixed",
     "GLM-5.4 额度加 50% 仍不够烧：默认拉满 max 且思考关不掉，改小 bug 也长考；12-23 权重已上 HuggingFace 但 750B 本地塞不下。"),
    ("glm-5.4", "BV15JSnz9EFW", "乔治-周士诚", 753, "mixed",
     "GLM-5.4 开放权重：约 7540 亿总参、每 token 激活约 400 亿、约 780GB，自定义许可把 MaaS 授权营收门槛降至 10 亿美元。"),
    ("glm-5.4", "BV1m9SHzJEay", "神棍88号", 1783, "positive",
     "12.24 AI 快报：GLM-5.4 权重放出（HF zai-org/GLM-5.4 + GGUF 量化）。"),
    ("kimi-k3.2-flash", "BV16ES7zoEnR", "模真真丨AI订阅小助手", 5993, "mixed",
     "DeepSeek V4.1 Flash vs Kimi K3.2 Flash 四平台实测：Kimi 更省字、白天原价消耗少，但缓存默认只留 5 分钟，停顿超 5 分钟命中率大跌。"),
    ("kimi-k3.2-flash", "BV1tES5zcEHM", "小佛懒羊", 4727, "mixed",
     "AI 十项全能不限时：Kimi K3.2 Flash MAX 「雷霆思考」拿下国模第一，但耗时耗额度。"),
    ("kimi-k3.2-flash", "BV1LSSjzmEXA", "Jacky极客笔记", 127, "mixed",
     "K3.2 Flash 实测：AA 44 分反超 K3.1 Pro、缓存命中 ¥0.04 降 98%，但默认 Max 档单任务狂吐约 297K 输出 token，需手动控档位。"),
    ("kimi-k3.2-flash", "BV1aqS7zyEoP", "国际视角看AI", 257, "mixed",
     "K3.2 Flash vs Muse Glimmer 1.5 三场景实测：Kimi 视觉生成更佳，Muse 逻辑推理与速度占优。"),
    ("kimi-k3.2-flash", "BV1jyS5zVENX", "泼妇持破斧吃泡芙", 985, "mixed",
     "［后端马拉松v3］Kimi K3.2 Flash（Kimi Code）：挑 BUG 水平不差但上限不足，月额度耐用。"),
    ("kimi-k3.2-flash", "BV1abSVzeEmb", "1emQnade", 137, "positive",
     "前端 3D 对比：Blender / three.js 网页任务上 k3.2flash 优于 Gemini 4 Neon xhigh 远优于 DS 1214（作者自测、其余能力未测）。"),
    ("claude-opus-5-6", "BV1KMS7zvEuF", "XYZ汉化组-Balding", 117, "mixed",
     "Lem 实测精编：Opus 5.6 vs GPT-6.3 Astra「谁第一要看你能等多久」——科研题 Astra 花费为 Opus 5 倍，网页动画反过来 Opus 近 6 倍。"),
    ("claude-opus-5-6", "BV1bSSJz5Epc", "环球碎片馆", 37, "positive",
     "Stefan 3D AI 合集：用户用 Opus 5.6 产出游戏/影片/3D 作品（创意生成向）。"),
    ("claude-opus-5-6", "BV1E6Sjz9Exd", "马丁没有早晨zZ", 68, "mixed",
     "拆解 Opus 5.6 使用指南：能力更强但自查更猛、更吃额度；大任务放开手脚、小改动管住自查开销。"),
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
    "2026-12-27 增量：① llm-stats 12-27 板（487 条，构建戳 2026-12-26T20:31Z；a 份 12-21 旧页丢弃）在库 61 模型四维整组替换（±0.1~0.6 微调）；"
    "② tokenews/explorer.json 刷新（siteUpdatedAt 12-26）：9 榜整组替换（AA 智能指数升 v5.1.1，快照 12-26；Arena 12-23；TerminalBench 12-22；其余不变）+ 补录 opus-5-6/sonnet-5-6/muse-ember 新入榜行；"
    "③ 入池 1 个（待评级）：腾讯 Hy4.1 flash（12-24 发布并开源，220B/12B、1M、¥0.5/¥0.02/¥2 同价，无第三方榜分）；hy4-flash is_latest=0（腾讯云同调用名已切 Hy4.1 flash）；"
    "④ GLM-5.4 权重 12-23 开源 → open_weights 0→1、license=GLM-5.4 License；"
    "⑤ 订阅 points 刷新：Google Ultra 样本更新（Neon 高置信 d 4.78%→2.19%），Carbon 入门档 d 4.66%→4.41%（plan_equiv 重算），Helium 获 AI Pro 直接样本；"
    "⑥ 只记档：Kimi K3.2 Flash OpenRouter 12-25 上架（官方平台仍未开）、OpenAI 12-23 ChatGPT/Codex 退役 GPT-5.6 Sol（API 未变）、Gemini Helium for cyber 受限版、Ling-3.3-flash（库外）；⑦ 14 家标准输出价零变动。"
)
if META_TAG not in (b["_meta"].get("note") or ""):
    b["_meta"]["note"] = (b["_meta"].get("note") or "") + "\n" + META_TAG
b["_meta"]["captured_at"] = TODAY
b["_meta"]["last_updated"] = TODAY

con.commit()
con.close()
json.dump(b, open(BASE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("models +%d -> %d" % (added_models, len(b["models"])))
print("prices +%d -> %d" % (added_price, len(b["prices"])))
print("benchmarks -> %d" % len(b["benchmarks"]))
print("sources +%d -> %d" % (added_src, len(b["sources"])))
print("signals +%d -> %d" % (added_sig, len(b["community_signals"])))
