# -*- coding: utf-8 -*-
"""2027-01-03 daily update (window 12/30/2026 -> 01/03/2027, 4 days).

Findings:
  1. llm-stats board 2027-01-03 (build 2027-01-02T20:31Z, 492 rows, +1: Grok 5 Beta #9)
     -> whole-group replacement for 63 tracked models (incl. new grok-5-beta), board_date 2027-01-03.
  2. Grok 5 Beta (xAI / SpaceX SI, 2026-12-31) enters pool: llm-stats #9 (55.25/52.53/36.69/42.75),
     AA v5.1.1 index 59.78 + AA TerminalBench 68.18 via explorer; list $2/$0.20/$6, beta 50% off
     $1/$0.10/$3 (<256k), 576k ctx / 128k out, medium default [low/medium/high/max]; 1.8T Looped Transformer.
     grok-4.7 is_latest -> 0.
  3. tokenews/explorer.json (siteUpdatedAt 2027-01-02): 9 boards refreshed; AA intel/CodingAgent/TB/OpenDesign
     snapshot 2027-01-02 (in-pool values 0 changed), Arena Code 12-29 (+hy4.1-flash, +muse-glimmer-1-5),
     Arena Agent 12-28 (+muse-glimmer-1-5), Vals VibeCode 12-31 (+kimi-k3.2-flash) -> board values changed.
     Subscription points: official consumer tiers updated (OpenAI gpt-6.3/gpt-6.2 astra; Google neon/argon/
     helium direct sample/3.8-flash; Anthropic sonnet-5.6/5.5 & opus-5.6). Rebuild subscription_quota.json,
     plan_equiv, task_cost sub_*, plans.
  4. Prices: Gemini 3.8 Flash intro price ended 2027-01-01 -> standard $1.50/$7.50 (cached $0.15);
     estimated CNY row 5.33/26.6 -> 10.65/53.25; task_cost & effort_tiers cost_per_task x2.
     Tencent Hy4 promo 50% extended to 2027-03-31 (¥3/¥9/¥0.15; standard ¥6/¥18 unchanged).
     Anthropic cached read correction: Sonnet 5.6 / Sonnet 5.5 $0.20 -> $0.10 (official pricing page).
     MiniMax M3.1 Flash / DeepSeek prices unchanged (OpenRouter noise not accepted).
  5. Record only: MiniMax M4 weights ETA 2027-01-04 (HF countdown, not released);
     ChatGPT Pro (100/200/500) adds monthly API credits $100/$200/$500 (2027-01-02);
     Alibaba Qwen-Audio-4 / Qwen-Image-3.5 (branch lines); Meta Muse Image 2;
     Zhipu GLM-5.5 still unreleased; Apodex Flash 1.0 / River-1-Base (outside 14 vendors);
     Gemini 3.8 Flash deprecated at Google/AA (already is_latest=0 in pool).
"""
import json
import os
import re
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
BASE = "baseline.json"
DB = "llm_intel.db"
TODAY = "2027-01-03"

b = json.load(open(BASE, encoding="utf-8"))
models = {m["id"]: m for m in b["models"]}
con = sqlite3.connect(DB)
cur = con.cursor()

# ============================================================ 1. new model grok-5-beta
if "grok-5-beta" not in models:
    b["models"].append({
        "id": "grok-5-beta", "vendor_id": "xai", "name": "Grok 5 Beta",
        "generation": "5", "tier": "flagship", "release_date": "2026-12-31",
        "release_precision": "day", "total_params_b": 1800.0, "active_params_b": None,
        "arch": "Looped Transformer（循环式，1.8T 总参；训练 100T token，22 万张 GB300 / 11 天）",
        "context_in": 576000, "context_out": 128000, "multimodal_in": 1,
        "open_weights": 0, "license": "Proprietary", "is_latest": 1,
        "notes": ("xAI / SpaceX SI 新一代前沿模型（2026-12-31 发布，限量 Beta：企业团队 + 受邀/Ultra 灰度，非全量开放）。"
                  "1.8T 总参循环 Transformer（Looped）、576K 上下文 / 128K 输出、文+图入、四档思考 low/medium(默认)/high/max；"
                  "API 标价 $2 入 / $0.20 缓存 / $6 出（<256K），Beta 期 5 折 $1/$0.10/$3；≥256K 提示翻倍 $4/$0.40/$12（Beta $2/$0.20/$6）；1M 长上下文 Beta 后按标准 3 倍。"
                  "llm-stats 2027-01-03 板 #9（55.25/52.53/36.69/42.75）；AA v5.1.1 智能指数 59.78（high 档）、AA TerminalBench 4.1 68.18%；"
                  "官方自报 SWE-Marathon v1.2 85.0%、CodeBench 4.1 67.5%、HLE-Diamond 60.2%（明显偏编程/Agent，硬推理弱于 Opus 5.6 的 75.9%）；"
                  "AA 实测单任务成本 medium $1.7594 / high $2.979 / max $6.965；社区实测：干活/游戏开发强、聊天与知识答对率一般。"
                  "⚠️ Beta 受限访问、正式价与 1M 上下文待 Beta 结束；grok-4.7 退居前代（is_latest=0，仍计分）。")
    })
    models = {m["id"]: m for m in b["models"]}

if models["grok-4.7"].get("is_latest") != 0:
    models["grok-4.7"]["is_latest"] = 0
    tag = "2027-01-03：已被 Grok 5 Beta（12-31 限量 Beta 发布，llm-stats #9 / AA 59.78）接替 → is_latest=0，历史分与价格保留"
    if tag not in (models["grok-4.7"].get("notes") or ""):
        models["grok-4.7"]["notes"] = (models["grok-4.7"].get("notes") or "") + " ｜**" + tag + "**。"

# ============================================================ 2. notes / flags
NOTE_TAGS = [
    ("grok-5-beta",
     "2027-01-03：入池即 #9（llm-stats 55.25/52.53/36.69/42.75），另有 AA v5.1.1 智能指数 59.78、AA TerminalBench 4.1 68.18%；"
     "$2/$0.20/$6（Beta 5 折 $1/$0.10/$3），576K ctx；AA 单任务成本 medium $1.76、high $2.98、max $6.97（high 与 max 同为约 60 分，high 便宜 57%）",
     {}),
    ("gemini-3-8-flash",
     "2027-01-03：**引入期价 2027-01-01 到期**，标准档输入 $0.75→$1.50、输出 $3.75→$7.50、缓存读 $0.075→$0.15（官方页仍标 through 12-31 / starting 01-01）；"
     "task_cost 与 effort_tiers 单任务成本同步 ×2；AA 已标 deprecated→gemini-4-hydrogen（本行 11/12 起已 is_latest=0）",
     {}),
    ("hy4",
     "2027-01-01：腾讯云 Hy4 限时 5 折延长至 2027-03-31（输入 ¥3 / 输出 ¥9 / 缓存 ¥0.15；标准价 ¥6/¥18 未变；原定元旦恢复原价）",
     {}),
    ("hy4.1-flash",
     "2027-01-03：tokenews 12-29 快照首次收录 Arena Code WebDev 1632.3 → 获首个第三方分并转入评分；llm-stats 仍只列条目（四维 null）",
     {}),
    ("minimax-m4",
     "2026-12-31：HF 官方页挂出权重倒计时，当前预计 2027-01-04 开放（北京时间 01-05 凌晨）；许可证/精度/是否同公开版未公布 → open_weights 仍 0",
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

# ============================================================ 3. prices
# 3a. price rows whose values change identity -> drop old from baseline & DB, append new
def drop_price(model_id, scenario, currency=None):
    b["prices"] = [p for p in b["prices"] if not (
        p["model_id"] == model_id and p.get("scenario", "standard") == scenario
        and (currency is None or p.get("currency") == currency))]
    if currency:
        cur.execute("DELETE FROM prices WHERE model_id=? AND scenario=? AND currency=?", (model_id, scenario, currency))
    else:
        cur.execute("DELETE FROM prices WHERE model_id=? AND scenario=?", (model_id, scenario))

# gemini-3-8-flash estimated CNY row: old 5.33/26.6 -> 10.65/53.25
drop_price("gemini-3-8-flash", "estimated", "CNY")
b["prices"].append({"model_id": "gemini-3-8-flash", "region": "INTL", "currency": "CNY", "scenario": "estimated",
                    "input_per_m": 10.65, "cached_per_m": None, "output_per_m": 53.25,
                    "source_url": "USD 1.5/7.5 @ 7.1", "captured_at": TODAY})
# standard USD row: add cached 0.15 (identity unchanged -> seed updates cached)
for p in b["prices"]:
    if p["model_id"] == "gemini-3-8-flash" and p.get("scenario") == "standard" and p.get("currency") == "USD":
        p["cached_per_m"] = 0.15
        p["captured_at"] = TODAY
    # Anthropic Sonnet cached read correction 0.20 -> 0.10
    if p["model_id"] in ("claude-sonnet-5-5", "claude-sonnet-5-6") and p.get("scenario") == "standard" and p.get("currency") == "USD":
        if p.get("cached_per_m") == 0.2:
            p["cached_per_m"] = 0.10
            p["captured_at"] = TODAY

# hy4 promo extended to 2027-03-31 (changes promo_until -> identity changes)
drop_price("hy4", "promo", "CNY")
b["prices"].append({"model_id": "hy4", "region": "CN", "currency": "CNY", "scenario": "promo",
                    "input_per_m": 3.0, "cached_per_m": 0.15, "output_per_m": 9.0,
                    "promo_until": "2027-03-31",
                    "source_url": "https://cloud.tencent.com/document/product/1823/130055", "captured_at": TODAY})

# grok-5-beta price rows (list price; beta 50% off noted in notes; promo row added for actual beta price)
have_price = {(p["model_id"], p.get("scenario", "standard"), p.get("currency"), p.get("region")) for p in b["prices"]}
NEW_PRICES = [
    {"model_id": "grok-5-beta", "region": "INTL", "currency": "USD", "scenario": "standard",
     "input_per_m": 2.0, "cached_per_m": 0.2, "output_per_m": 6.0,
     "source_url": "https://docs.x.ai/docs/pricing", "captured_at": TODAY},
    {"model_id": "grok-5-beta", "region": "INTL", "currency": "CNY", "scenario": "estimated",
     "input_per_m": 14.2, "cached_per_m": None, "output_per_m": 42.6,
     "source_url": "USD 2/6 @ 7.1", "captured_at": TODAY},
]
for p in NEW_PRICES:
    key = (p["model_id"], p["scenario"], p["currency"], p["region"])
    if key in have_price:
        continue
    b["prices"].append(p)
    have_price.add(key)

# ============================================================ 4. llm-stats whole-group replacement
ls_rows = json.load(open("_ls_rows_20270103.json", encoding="utf-8"))
ls_rows = [x for x in ls_rows if x.get("board_date") == TODAY]
REFRESHED = sorted({x["model_id"] for x in ls_rows})
b["benchmarks"] = [x for x in b["benchmarks"]
                   if not (str(x["leaderboard"]).startswith("llm-stats") and x["model_id"] in REFRESHED)]
q = ",".join("?" * len(REFRESHED))
cur.execute("DELETE FROM benchmarks WHERE leaderboard LIKE ? AND model_id IN (%s)" % q,
            ("llm-stats-%",) + tuple(REFRESHED))
print("deleted llm-stats rows:", cur.rowcount, "for", len(REFRESHED), "models")
b["benchmarks"].extend(ls_rows)

# ============================================================ 5. 9 explorer boards
ex = json.load(open("_tokenews_explorer_20270103.json", encoding="utf-8"))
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


pool = {norm(m["id"]): m["id"] for m in b["models"]}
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

# ============================================================ 6. subscription rebuild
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
three = {m["id"] for m in b["models"] if m["vendor_id"] in ("anthropic", "openai", "google")}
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
best = {}
for x in pts:
    k = (x["plan_id"], x["model_id"])
    o = best.get(k)
    if o is None or (conf_rank.get(x["confidence"], 0), x["data_date"] or "") > (conf_rank.get(o["confidence"], 0), o["data_date"] or ""):
        best[k] = x
pts = sorted(best.values(), key=lambda x: (x["vendor_id"], x["plan_id"], x["model_id"]))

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

sub_doc = {
    "_meta": {
        "captured_at": TODAY,
        "source": "https://tokenews.xyz/data/explorer.json (Real API Pricing, MIT; generatedAt 2027-01-01, siteUpdatedAt 2027-01-02)",
        "formula": "真实混合单价 = 订阅价 ÷ 用户实际能用到的月 token；d = 月费 ÷ API等值 = real_usd_per_mtok ÷ list_blended_usd_per_mtok",
        "notes": "token 额度全部为第三方实测/推算（厂商不公布）；monthly_yi 单位为亿 token，含缓存读取。"
                 "confidence: high/medium/low；data_date 为样本日期。entry_plan = 该模型可用套餐中月费最低档。"
                 "2027-01-03: official consumer-tier points refreshed (OpenAI gpt-6.3/gpt-6.2 astra higher confidence; "
                 "Google neon/argon/3.8-flash new allowance samples, helium now direct AI Pro sample; Anthropic sonnet 5.6/5.5 "
                 "& opus 5.6 d via weighted reverse formula after source dropped d/list_blended).",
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

# rebuild plan_equiv rows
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
        vd = VENDOR_DEFAULT.get(next(m["vendor_id"] for m in b["models"] if m["id"] == mid))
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
print("plan_equiv rebuilt:", len(new_pe), "skipped", skipped)
b["prices"] = [p for p in b["prices"] if not (p.get("scenario") == "plan_equiv" and p["model_id"] in three)]
b["prices"].extend(new_pe)
cur.execute("DELETE FROM prices WHERE scenario='plan_equiv' AND model_id IN (%s)" % ",".join("?" * len(three)),
            sorted(three))
print("deleted old plan_equiv rows:", cur.rowcount)
print("subscription points:", len(pts), "entry models:", len(entry))

# plans quota_desc regenerate from points
plans = {p["id"]: p for p in b["plans"]}
for pm in plans_meta:
    pid = pm["plan_id"]
    rows_p = sorted([x for x in pts if x["plan_id"] == pid], key=lambda x: -x["monthly_yi"])[:3]
    if rows_p:
        desc = "据 tokenews / AI Plan Diff 实测推算：" + "、".join(
            "%s 约 %.1f 亿 tok/月" % (x["model_id"], x["monthly_yi"]) for x in rows_p)
    else:
        desc = "无官方 token 额度公开"
    if pid in plans:
        plans[pid]["quota_desc"] = desc
        plans[pid]["models_allowed"] = json.dumps(sorted({x["model_id"] for x in pts if x["plan_id"] == pid}), ensure_ascii=False)
        plans[pid]["captured_at"] = TODAY
    else:
        row = {
            "id": pid, "vendor_id": pm["vendor_id"], "name": pm["name"],
            "price_cny_month": pm["fee_cny"], "quota_desc": desc,
            "models_allowed": json.dumps(sorted({x["model_id"] for x in pts if x["plan_id"] == pid}), ensure_ascii=False),
            "client_whitelist": json.dumps(["Claude Code"] if pm["vendor_id"] == "anthropic" else
                                           (["Codex"] if pm["vendor_id"] == "openai" else ["Antigravity", "Gemini app"]), ensure_ascii=False),
            "tos_note": "厂商不公布 token 额度；此处月 token 为 tokenews/AI Plan Diff 第三方实测推算（confidence 见 subscription_quota.json）",
            "source_url": "https://aiplandiff.com/zh/usage-limits + https://tokenews.xyz/data/explorer.json",
            "captured_at": TODAY,
        }
        plans[pid] = row
b["plans"] = list(plans.values())

# ============================================================ 7. sources
NEW_SOURCES = [
    {"platform": "leaderboard", "url": "https://llm-stats.com/leaderboards/llm-leaderboard",
     "title": "llm-stats 全量榜（01-03 板，构建 2027-01-02T20:31Z）：492 条，新增 Grok 5 Beta #9（55.25/52.53/36.69/42.75）",
     "excerpt": "三份 cachebuster 字节完全一致（864,989B）、构建 2027-01-02T20:31:04Z，解析 492 条（+1）。新增仅 Grok 5 Beta（#9，xAI，2026-12-31，"
                "1.8T 参数 / 100T 训练 token / 576K ctx，in $2 out $6）；在库 62 模型四维整体微调 −0.3~+0.05（Opus 5.6 60.06→59.93、Fable 5.2 58.26→57.99、"
                "Kimi K3.2 Flash 47.69→47.49）；Hy4.1 flash 仍列条目四维 null；GLM-5.4 四维 null。",
     "tags": "llm-stats,leaderboard,01-03,board"},
    {"platform": "leaderboard", "url": "https://tokenews.xyz/data/explorer.json",
     "title": "tokenews / Real API Pricing 数据集（01-03 抓取：siteUpdatedAt 2027-01-02）：9 榜刷新，Arena/Vals 新收录 4 个在库模型行，订阅官方档大更新",
     "excerpt": "generatedAt 2027-01-01 / siteUpdatedAt 2027-01-02。AA 智能指数 v5.1.1、AA CodingAgent v2.1、AA TerminalBench 4.1、OpenDesign 四榜 snapshot 升 2027-01-02："
                "在库值 0 变动，新增 grok-5-beta（AA 59.78 / TB 68.18）；Arena Code 12-29（57 个在库值变动，+hy4.1-flash 1632.3、+muse-glimmer-1-5 1589.1）、"
                "Arena Agent 12-28（51 个变动，+muse-glimmer-1-5 −7.46）、Vals VibeCode 12-31（+kimi-k3.2-flash 86.49）；TerminalBench 12-22 / ProgramBench 12-21 不变。"
                "订阅 points 官方档更新：OpenAI gpt-6.3-astra d 4.02% (high, 6.31 亿tok)、gpt-6.2-astra 12.09% (medium, 2.1 亿)；Google neon d 7.33%、helium 获 AI Pro 直接样本 d 9.53%、"
                "argon d 45.71%、3.8-flash 月额度 37.83 亿、carbon 44.67 亿(Ultra5x)；Anthropic sonnet 5.6 d 经加权公式回推 2.65%、sonnet 5.5 2.65%、opus 5.6 1.67%。",
     "tags": "benchmark,subscription,dataset,real-api-pricing"},
    {"platform": "docs", "url": "https://x.ai/news/grok-5",
     "title": "xAI / SpaceX SI 官方博客《Introducing Grok 5》（2026-12-31）：Grok 5 Beta 发布，$2/$6/$0.2，Beta 期 API 5 折",
     "excerpt": "2026-12-31 发布 Grok 5 Beta（奠基编程、工程、科学；申请制 Beta，企业客户联系客户经理）。官方对比表：AA Intelligence Index v5.1.1 60、GDPx 30%、"
                "CodeBench 4.1 67.5%、SWE-Marathon v1.2 85.0%、Terminal-Bench 4.1 67.7%、HLE-Diamond 60.2%、AA-Briefcase 1822、Terminal-Bench-Science 78.6%。"
                "定价：$2/M input、$6/M output、$0.2/M cached；Beta 期间 5 折 + 更高限额；1M 长上下文 Beta 结束后按标准价 3 倍提供。",
     "tags": "xai,grok-5-beta,release,pricing,verified"},
    {"platform": "docs", "url": "https://docs.x.ai/docs/pricing",
     "title": "xAI 官方定价/模型页（01-03 实读）：grok-5-beta 576K 上下文、竖/中/高/最大四档思考，标价 $2/$0.2/$6、Beta 价 $1/$0.1/$3",
     "excerpt": "grok-5-beta：context 576k tokens，output limit 128k，reasoning low/medium(默认)/high/max，prompt ≥256k 长上下文费率 $4/$0.4/$12（Beta $2/$0.2/$6），"
                "List price $2.00 in / $0.20 cached / $6.00 out，Beta 50% off $1.00/$0.10/$3.00；Beta 期仅限获选企业团队，无权限团队看不到该模型。"
                "grok-4.7 仍为通用默认（$2/$0.5/$6，500K，≥200k 翻倍为 $4/$1/$12）。",
     "tags": "xai,grok-5-beta,grok-4.7,pricing,verified"},
    {"platform": "docs", "url": "https://artificialanalysis.ai/models/grok-5",
     "title": "Artificial Analysis 模型页（01-03 实读）：Grok 5 四档 AA 指数 47.72/56.77/59.78/59.64，默认 medium 单任务 $1.76、high $2.98、max $6.97",
     "excerpt": "AA release slug grok-5（Grok 5）：defaultEffort medium；low 47.72 / medium 56.77 / high 59.78 / max 59.64；"
                "intelligenceIndexCostPerTask cost.total：low $0.4717 / medium $1.7594 / high $2.9791 / max $6.9655；contextWindowTokens 500000（官方 576K），"
                "文+图入、文出、闭源、参数未列；AA-Omniscience 幻觉率 6.1%、知识准确率 48.5%。",
     "tags": "xai,grok-5-beta,aa,benchmark,verified"},
    {"platform": "docs", "url": "https://ai.google.dev/gemini-api/docs/pricing",
     "title": "Google Gemini API 定价页（01-03 实读）：Gemini 3.8 Flash 促销到期，现价 $1.50/$0.15/$7.50（Input/Cache/Output）",
     "excerpt": "Gemini 3.8 Flash 页内写明：Input $0.75 through December 31, 2026 / $1.50 starting January 1, 2027；Output $3.75 → $7.50；"
                "Context caching $0.075 → $0.15（存储 $0.50 → $1.00/1M/hr）；Batch/Flex $0.375/$1.875 → $0.75/$3.75；Priority $1.35/$6.75 → $2.70/$13.50。"
                "Gemini Helium $1.50/$7.50（缓存 $0.075）未变；页面仍保留 3.8 Flash 章节（AA 侧标注 deprecatedTo gemini-4-hydrogen）。",
     "tags": "google,gemini-3.8-flash,pricing,verified"},
    {"platform": "docs", "url": "https://platform.claude.com/docs/en/about-claude/pricing",
     "title": "Anthropic 官方定价页（01-03 实读）：Claude Sonnet 5.6 / 5.5 缓存读取 $0.10（库内原记 $0.20，已修正）",
     "excerpt": "Opus 5.6 $4 / 缓存读 $0.20 / $20；Sonnet 5.6 与 Sonnet 5.5 均为 $2 / 缓存读 $0.10 / $10；Haiku 5.5 ≤100K $0.10/$0.01/$0.50（>100K $0.50/$0.05/$2.50）；"
                "Fable 5.2 $8 / 缓存读 $0.20 / $40；缓存写 5min 1.25×、1h 2×。无 2026-12/2027-01 价格变动公告。",
     "tags": "anthropic,pricing,cached,verified"},
    {"platform": "news", "url": "https://aiduo.io/zh/changes",
     "title": "Aiduo 价格变动（01-01~01-02）：Gemini 3.8 Flash 涨价生效、腾讯混元 Hy4 五折延至 2027-03-31、ChatGPT Pro 新增每月 API 额度",
     "excerpt": "2027-01-01 Gemini 3.8 Flash 介绍价结束 $0.75/$3.75 → $1.50/$7.50；腾讯混元 Hy4 5 折延长至 2027-03-31（¥3/¥9/¥0.15，原定元旦恢复原价，2027-04-01 起恢复 ¥6/¥18）；"
                "2027-01-02 ChatGPT Pro 100/200/500 每月赠送 API 额度 $100/$200/$500（订阅满 7 天可领、月费不变）；"
                "百炼 Token Plan 新用户首月半价已结束；无其他 14 家在库模型官方调价。",
     "tags": "price-change,google,tencent,openai"},
    {"platform": "news", "url": "https://www.tmtpost.com/8259821.html",
     "title": "钛媒体（01-01）：谷歌 Gemini 3.8 Flash 与 3.6 Flash 标准档涨价 100%，Batch/Flex/Priority/缓存/TTS 同步上调",
     "excerpt": "2027-01-01 起 Gemini Developer API 的 Gemini 3.8 Flash 与 3.6 Flash 标准档输入 $0.75→$1.50、输出 $3.75→$7.50（含思考 token）；Batch/Flex $0.375/$1.875→$0.75/$3.75；"
                "Priority $1.35/$6.75→$2.70/$13.50；缓存读 $0.075→$0.15、存储 $0.50→$1.00/M/hr；3.8 Flash TTS 文本输入 $0.50→$1.00、音频输出 $9→$18。",
     "tags": "google,gemini-3.8-flash,price-change,news"},
    {"platform": "news", "url": "https://www.163.com/dy/article/LFIP47F50511DSSR.html",
     "title": "量子位（01-01）：Grok 5 Beta 跨年夜发布——1.8T 循环 Transformer、22 万 GB300 训 11 天、AA 60 分、单任务成本不到 Opus 5.6 1/3",
     "excerpt": "SpaceX SI（原 xAI）2026-12-31 发布 Grok 5 Beta：1.8T 参数循环式 Transformer（上代 4.7 为 2.1T）、100 万亿 token 训练、22 万张 GB300 训 11 天；"
                "AA 综合智能指数 60（前代 34，+25）；AA-Briefcase 1822 Elo 登顶、AA-Omniscience 幻觉率 6%、Terminal-Bench-Science 13%→79%、SWE-Marathon v1.2 85%；"
                "HLE-Diamond 60.2% 落后 Opus 5.6 的 75.9%；标准价 $2/$6/缓存 $0.2、Beta 期 5 折 $1/$3/$0.1；≥256K 整单双倍费率；200 美元 Ultra 会员可直接体验、其余需申请；"
                "CodeBench 4.1 单任务 $4.27 vs Opus 5.6 $15.62；AA high/max 同分 ~60 但成本 $2.98 vs $6.97。",
     "tags": "xai,grok-5-beta,release,benchmark,news"},
    {"platform": "docs", "url": "https://huggingface.co/MiniMaxAI/MiniMax-M4",
     "title": "HuggingFace MiniMaxAI/MiniMax-M4（01-01 实读）：权重开放倒计时，当前预计 2027-01-04（尚未发布）",
     "excerpt": "页面显示 Upcoming release / Open weights are coming to Hugging Face，Current ETA 2027-01-04（北京时间 01-05 凌晨）；"
                "许可证、精度、是否公开版未公布；Weights not released yet -> 库内 open_weights 仍 0。官方文档：2.74T total / 66B active / 1M ctx / natively multimodal。",
     "tags": "minimax,minimax-m4,open-weights,eta"},
    {"platform": "news", "url": "https://aifrontierpost.com/articles/minimax-m4-weights-january-4-hugging-face-dec31",
     "title": "AI Frontier Post（12-31）：MiniMax 终于给 M4 权重定档 1 月 4 日——ChatGPT 级的 2.74T 开源旗舰仍待许可证/精度",
     "excerpt": "MiniMax 在 HF 挂出 MiniMaxAI/MiniMax-M4 upcoming-release 页（ETA 2027-01-04，约 1.4TB@4bit，非个人电脑可跑）；"
                "模型 12-03 起 API-only（$0.80/$3.10），官方称安全评估后开放；截至 12-29 GitHub 仍写 'We will release the weights soon'，许可证未定。",
     "tags": "minimax,minimax-m4,open-weights,news"},
    {"platform": "news", "url": "https://news.qq.com/rain/a/20261231A0D6ST00",
     "title": "腾讯新闻（12-31）：智谱 GLM-5.5（3 万亿级）等国产旗舰排队发布——仍属传闻、官方未官宣",
     "excerpt": "报道称智谱 GLM-5.5 参数规模约 3 万亿、重点优化长程任务/编码/原生多模态，结合 1 月 8 日解禁节点预计 2027 年 1 月上旬发布；"
                "modelbrief 追踪页 01-01 核查：Z.ai 从未发布 GLM-5.5 公告，无模型卡/权重/API/价格 → 只记档不入池。MiniMax M4（已发布）、Kimi K3.1 Pro、Qwen4 Max 参数 2.4~2.8T。",
     "tags": "zhipu,glm-5.5,rumor"},
    {"platform": "docs", "url": "https://api-docs.deepseek.com/quick_start/pricing",
     "title": "DeepSeek 官方价目页（01-03 实读）：deepseek-flash=V4.1-Flash-1214，峰时 $0.30/$1.20、闲时 $0.15/$0.60 未变",
     "excerpt": "模型版本仍为 DeepSeek-V4.1-Flash-1214 与 DeepSeek-V4-Pro-0813；空闲时段输入 ¥1 / 命中 ¥0.02 / 输出 ¥4，高峰时段 ¥2 / ¥0.04 / ¥8（V4 Pro 闲时 ¥4.5/¥0.15/¥13.5、高峰 ¥9/¥0.3/¥27）；"
                "旧名 deepseek-v4-flash / vision-exp 仍可调用并按 Flash 价计费；周末与法定节假日全天空闲价。价格未变。",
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

# ============================================================ 8. community signals
SIGNALS = [
    ("grok-5-beta", "BV16h2qzzEvi", "崔珏AI实验室", 6461, "positive",
     "马斯克跨年夜发布 Grok 5：同提示词对比 GPT-6.3 Astra / Opus 5.6 界面审美，称审美反超 Gemini 4、写代码便宜近 4 倍；1.8T 循环架构、22 万 GB300 训 11 天。"),
    ("grok-5-beta", "BV1i32ezdEBV", "GoldenSpiderAI", 7966, "mixed",
     "实测 Grok 5（全面对比 Opus 5.6、Astra 6.3、Neon）：综合实力最强的新模型之一，但并非样样第一。"),
    ("grok-5-beta", "BV1vj2izcE6W", "紫猫deck", 5385, "mixed",
     "Grok 5 Beta AA 综合从 34 升到 60、厂商前三；AA-Briefcase 1822 登顶、幻觉率 6% 但知识准确率仅 49%；high/max 同 60 分单任务成本差 $3.99；仍需邀请。"),
    ("grok-5-beta", "BV1gPmTz6EAW", "王不响AI", 3519, "mixed",
     "Grok 5 实测：干活更顺手，聊天却输了（编程/Agent 强，纯对话与知识问答不占优）。"),
    ("grok-5-beta", "BV1R72ezQEE7", "林晚晴讲Ai", 516, "negative",
     "别乱掏 $200 冲 Grok 5：顶配 Ultra 账户实测申请后仍提示排队灰度放号；API 内测五折后价格才是真便宜。"),
    ("grok-5-beta", "BV1jWmGzwEGM", "每日英语学习看世界", 212, "positive",
     "Bijan Bowen 实测 Grok 5 游戏开发：浏览器 OS、C++ 滑板、机械臂、地铁 FPS、3D 打印变形金刚、电视盒子等全程跑通。"),
    ("grok-5-beta", "BV1Ys2izREx9", "模真真官方", 480, "mixed",
     "Grok 5 三笔真账：AA-Briefcase 1822 登顶、幻觉率 6%，但 HLE-Diamond 仅 60.2% 落后 Opus 5.6；Beta 五折 $1/$3。"),
    ("grok-5-beta", "BV1Vmm3zoEmQ", "9年华", 102, "mixed",
     "Grok 5 第三方实测拆解：砍 3000 亿参数改循环架构回到第一梯队，6% 极低编造率靠不懂就直说，知识答对率与硬核推理仍是短板。"),
    ("grok-5-beta", "BV1U62hzuEX6", "SI狂热分子", 2015, "positive",
     "xQc 直播实测：Grok 5 一句话生成 3D 物理沙盒烟花游戏，xQc 夸张整活反应出圈。"),
    ("gemini-3-8-flash", "BV1So28zBEqe", "云雀知了", 412, "mixed",
     "0101 AI 早报：谷歌 Gemini 3.8 Flash 今天涨价翻倍，输入 1.50 美元旧 ID 也中招；同场 MiniMax M4 权重定档 1 月 4 日。"),
    ("gemini-3-8-flash", "BV1VZ2az2EP9", "欧鲸鲸的小屋", 184, "mixed",
     "Gemini API 元旦翻倍涨价：标准输入/思考输出/缓存/TTS 全面翻倍，转 Google AI Pro 订阅 + Batch 五折/缓存配置的账单对比。"),
    ("gemini-3-8-flash", "BV1gE28zvEbz", "赛博摸鱼指南", 131, "neutral",
     "元旦速报：Gemini Flash 今天起付费层翻倍、免费层不变（3.8 Flash / 3.6 Flash 介绍价结束）。"),
    ("gemini-3-8-flash", "BV1Rm28zyEX9", "藤梨Ethan", 301, "mixed",
     "Codex 9 点重置与 Gemini 3.8 Flash 翻倍同日报；旧 ID 同样按新价计费。"),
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

# ============================================================ 9. meta
META_TAG = (
    "2027-01-03 增量：① llm-stats 01-03 板（492 条，构建 2027-01-02T20:31Z，三份缓存一致）整组替换 63 个在库模型四维（±0.3 微调）；"
    "新增 Grok 5 Beta #9（55.25/52.53/36.69/42.75）并由 xAI 新发布入池（1.8T 循环架构、576K ctx、$2/$0.20/$6、Beta 5 折 $1/$0.10/$3、AA 59.78/单任务 $1.76，grok-4.7 is_latest=0）；"
    "② tokenews/explorer.json（siteUpdatedAt 2027-01-02）：9 榜整组替换——AA intel/CodingAgent/TB/OpenDesign 快照 01-02（在库值 0 变动，新增 grok-5-beta AA 59.78/TB 68.18）；"
    "Arena Code 12-29（57 处变动 + hy4.1-flash 1632.3、muse-glimmer-1-5 1589.1）、Arena Agent 12-28（51 处 + muse-glimmer-1-5 −7.46）、Vals VibeCode 12-31（+kimi-k3.2-flash 86.49）→ hy4.1-flash 由待评级转入评分；"
    "③ 订阅口径重建：官方消费者档 points 更新（OpenAI gpt-6.3-astra d 4.17→4.02% (high)、gpt-6.2-astra 15.01→12.09%；Google neon 5.69→7.33%、helium 获 AI Pro 直接样本 9.53%、argon 59.69→45.71%、3.8-flash d 3.54→1.68%；Anthropic sonnet-5.6/5.5 2.65%、opus-5.6 1.67%）→ plan_equiv 27 模型重算、task_cost sub_* 重算；"
    "④ 价格：Gemini 3.8 Flash 介绍价 01-01 到期 → $1.50/$0.15/$7.50（+100%，版内 output >10% 阈值触发）、estimated CNY 10.65/53.25、task_cost/effort_tiers ×2；腾讯 Hy4 五折延至 2027-03-31；Anthropic Sonnet 5.6/5.5 缓存读价修正 $0.20→$0.10；"
    "⑤ 只记档：MiniMax M4 权重 ETA 2027-01-04（HF 倒计时，未发布）、ChatGPT Pro 100/200/500 每月赠 API 额度 $100/$200/$500、Qwen-Audio-4 / Qwen-Image-3.5、Meta Muse Image 2、GLM-5.5 仍未发、Apodex Flash 1.0 / River-1-Base（库外）、Gemini 3.8 Flash 已 deprecated→Hydrogen。"
)
if META_TAG not in (b["_meta"].get("note") or ""):
    b["_meta"]["note"] = (b["_meta"].get("note") or "") + "\n" + META_TAG
b["_meta"]["captured_at"] = TODAY
b["_meta"]["last_updated"] = TODAY

con.commit()
con.close()
json.dump(b, open(BASE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("prices -> %d" % len(b["prices"]))
print("benchmarks -> %d" % len(b["benchmarks"]))
print("sources +%d -> %d" % (added_src, len(b["sources"])))
print("signals +%d -> %d" % (added_sig, len(b["community_signals"])))
print("models ->", len(b["models"]))
