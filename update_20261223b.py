# -*- coding: utf-8 -*-
"""2026-12-23b methodology upgrade:
  (1) broaden the leaderboard scope with 9 fresh third-party boards taken from
      the tokenews.xyz / Real API Pricing explorer dataset (snapshots 12-20..12-22)
      -> replaces the stale AA v4.2 + AA-Coding-Index groups, adds 7 new boards.
  (2) switch Anthropic / OpenAI / Google to SUBSCRIPTION pricing: per-model
      entry-plan token allowance (monthly_yi) + discount factor d from the same
      dataset; plan_equiv price rows recomputed from d; task_cost gets sub_*.
"""
import json
import os
import sqlite3

TODAY = "2026-12-23"
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

ex = json.load(open("_tokenews_explorer_20261223.json", encoding="utf-8"))

b = json.load(open("baseline.json", encoding="utf-8"))
con = sqlite3.connect("llm_intel.db")
cur = con.cursor()

# ---------------- mapping tokenews model slug -> pool model id ----------------
import re


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


pool = {norm(r[0]): r[0] for r in cur.execute("select id from models")}
ALIAS = {"ernie-5.5-flash-preview": "ernie-5.5-flash"}


def map_model(slug):
    return ALIAS.get(slug) or pool.get(norm(slug))


# ============================================================ 1. boards
BOARDS = {
    "aa_intelligence_index_v5_1": ("AA-v5.1-Intelligence", "intelligence_index", 1),
    "aa_coding_agent_index_v2_1": ("AA-v2.1-CodingAgent", "coding_agent_index", 0),
    "terminal_bench_v4_1": ("TerminalBench-4.1", "tb41_pct", 0),
    "aa_terminal_bench_v4_1": ("AA-TerminalBench-4.1", "aa_tb41_pct", 0),
    "arena_code_current": ("Arena-Code-WebDev", "arena_score", 0),
    "arena_agent_mode_current": ("Arena-Agent-Overall", "net_improvement_pct", 0),
    "open_design_arena_current": ("OpenDesign-Arena", "quality_score", 0),
    "vals_vibe_code_v1_1_1": ("Vals-VibeCode-1.1.1", "vibe_code_pct", 0),
    "vals_programbench_v1": ("Vals-ProgramBench", "raw_pass_pct", 0),
}
OLD_GROUPS = ["AA", "AA-Coding-Index"]

confs = ex["configurations"]
by_board = {}
for c in confs:
    if c.get("score") is None:
        continue
    by_board.setdefault(c["board"], []).append(c)


def select_max(rows):
    """per model keep the highest-scoring configuration (best effort level)."""
    best = {}
    for r in rows:
        m = r["model"]
        if m not in best or r["score"] > best[m]["score"]:
            best[m] = r
    return best


new_rows = []
print("=== boards ===")
for bk, (lb, metric, ov) in BOARDS.items():
    meta = ex["boards"][bk]
    rows = by_board.get(bk, [])
    best = select_max(rows)
    ranked = sorted(best.values(), key=lambda r: -r["score"])
    rank_of = {r["model"]: i + 1 for i, r in enumerate(ranked)}
    hit = 0
    for m, r in best.items():
        mid = map_model(m)
        if not mid:
            continue
        new_rows.append({
            "model_id": mid, "leaderboard": lb, "metric": metric,
            "value": round(float(r["score"]), 2),
            "is_overall": ov, "rank_in_board": rank_of[m], "n_in_board": len(best),
            "board_date": meta["snapshot"], "confidence": "verified",
            "source_url": meta["url"],
        })
        hit += 1
    print("%-30s -> %-24s models=%3d in_pool=%2d snapshot=%s" % (bk, lb, len(best), hit, meta["snapshot"]))
print("total new rows", len(new_rows))

# replace old stale groups in baseline; delete from DB
b["benchmarks"] = [x for x in b["benchmarks"] if x["leaderboard"] not in OLD_GROUPS]
cur.execute("DELETE FROM benchmarks WHERE leaderboard IN (%s)" % ",".join("?" * len(OLD_GROUPS)), OLD_GROUPS)
print("deleted old AA rows:", cur.rowcount)
# drop any previous rows of the new boards (idempotency)
new_lbs = [v[0] for v in BOARDS.values()]
cur.execute("DELETE FROM benchmarks WHERE leaderboard IN (%s)" % ",".join("?" * len(new_lbs)), new_lbs)
b["benchmarks"] = [x for x in b["benchmarks"] if x["leaderboard"] not in new_lbs]
b["benchmarks"].extend(new_rows)

# ============================================================ 2. subscription
VENDOR_MAP = {"Anthropic": "anthropic", "OpenAI": "openai", "Google": "google"}
THIRD_PARTY = ("cursor", "devin", "droid", "command_code", "opencode", "copilot", "qoder",
               "trae", "zed", "factory", "windsurf", "kilo", "roo", "cline", "amp", "codex")
# official consumer plans only, keyed by fee tier (tier id = vendor-fee)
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
        # AI Plan Diff weighting: cache-read / fresh-input / output share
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
        us_ = usd_std.get(map_model(p.get("model") or ""))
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

# dedupe same (plan,model): keep highest confidence then latest data_date
conf_rank = {"high": 3, "medium": 2, "low": 1, None: 0}
best = {}
for x in pts:
    k = (x["plan_id"], x["model_id"])
    old = best.get(k)
    if old is None or (conf_rank.get(x["confidence"], 0), x["data_date"] or "") > (conf_rank.get(old["confidence"], 0), old["data_date"] or ""):
        best[k] = x
pts = sorted(best.values(), key=lambda x: (x["vendor_id"], x["plan_id"], x["model_id"]))

# entry plan per model = lowest-fee official tier with a point for that model
entry = {}
for x in pts:
    m = x["model_id"]
    if m not in entry or x["fee_usd"] < entry[m]["fee_usd"]:
        entry[m] = x
print("\n=== subscription points ===")
print("points", len(pts), "models with point", len(entry))

# vendor entry-tier default d (fallback for models without a direct point)
VENDOR_DEFAULT = {}
# representative entry-tier sample per vendor (flagship main model on the $20 plan)
VENDOR_DEFAULT_PICK = {"anthropic": ("anthropic-pro", "claude-opus-5-6"),
                       "openai": ("openai-plus", "gpt-6.2-sol"),
                       "google": ("google-ai-pro", "gemini-4-neon")}
for v, (pid, ref_mid) in VENDOR_DEFAULT_PICK.items():
    cand = [x for x in pts if x["plan_id"] == pid and x["model_id"] == ref_mid and x["d"] > 0]
    if not cand:
        cand = sorted([x for x in pts if x["plan_id"] == pid and x["d"] > 0], key=lambda x: x["d"])[:1]
    if cand:
        VENDOR_DEFAULT[v] = cand[0]
        print("fallback d for %-9s <- %s (%s) d=%.5f" % (v, cand[0]["model_id"], cand[0]["plan_id"], cand[0]["d"]))

# subscription_quota.json
plans_meta = []
for key, (pid, nm, vid) in sorted(PLAN_TIER.items(), key=lambda kv: (kv[0][0], kv[0][1])):
    fees = [x["fee_usd"] for x in pts if x["plan_id"] == pid]
    plans_meta.append({"plan_id": pid, "name": nm, "vendor_id": vid, "fee_usd": key[1],
                       "fee_cny": round(key[1] * 7.1, 2), "n_points": len(fees)})
sub_doc = {
    "_meta": {
        "captured_at": TODAY,
        "source": "https://tokenews.xyz/data/explorer.json (Real API Pricing, MIT; generatedAt 2026-12-02, siteUpdatedAt 2026-12-22)",
        "formula": "真实混合单价 = 订阅价 ÷ 用户实际能用到的月 token；d = 月费 ÷ API等值 = real_usd_per_mtok ÷ list_blended_usd_per_mtok",
        "notes": "token 额度全部为第三方实测/推算（厂商不公布）；monthly_yi 单位为亿 token，含缓存读取。"
                 "confidence: high/medium/low；data_date 为样本日期。entry_plan = 该模型可用套餐中月费最低档。",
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

# ---- rebuild plan_equiv rows for the three vendors ----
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

# ---- plans table: add OpenAI + Google plans, refresh Anthropic quota text ----
Q = {
    "anthropic-pro": "每 5 小时/每周双窗口；据 tokenews 实测：Opus 5.6/5.5 约 30.46 亿 tok/月、Sonnet 5.6/5.5 约 38.26 亿 tok/月（含缓存读取，编程负载）",
    "anthropic-max": "5 倍 Pro；Opus 5.6 约 152.3 亿 tok/月、Sonnet 5.6 约 191.3 亿 tok/月、Fable 5.2 约 18.49 亿 tok/月",
    "anthropic-ultra": "10 倍 Pro（取消 5 小时上限）；Opus 5.6 约 304.6 亿 tok/月、Sonnet 5.6 约 382.6 亿 tok/月",
    "openai-plus": "ChatGPT + Codex 共用周配额；GPT-6.2 Sol 约 15.16 亿 tok/月、GPT-6.3 Astra 约 5.73 亿 tok/月、GPT-6.2 Astra 约 1.59 亿 tok/月（推算·低置信）",
    "openai-pro100": "约 10 倍 Plus；GPT-6.2 Sol 约 151.6 亿 tok/月、GPT-6.3 Astra 约 36.4 亿 tok/月",
    "openai-pro200": "约 20 倍 Plus；GPT-6.2 Sol 约 303.2 亿 tok/月、GPT-6.3 Astra 约 76.24 亿 tok/月",
    "google-ai-pro": "5 小时 + 每周上限（分池：Gemini / Flow / Antigravity）；Gemini 4 Neon 约 7.1 亿 tok/月、4 Hydrogen 约 14.2 亿 tok/月（90% 缓存读取假设）",
    "google-ai-ultra5x": "AI Pro 的 5 倍；Gemini 4 Neon 约 43.3 亿 tok/月、4 Carbon 约 32.5 亿 tok/月",
    "google-ai-ultra20x": "AI Pro 的 20 倍；Gemini 4 Neon 约 141.6 亿 tok/月、4 Carbon 约 106.2 亿 tok/月",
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

# ============================================================ 3. sources
NEW_SOURCES = [
    {"platform": "benchmark", "url": "https://tokenews.xyz/data/explorer.json",
     "title": "tokenews / Real API Pricing 数据集：9 个能力榜（AA v5.1 / TB 4.1 / Arena / Vals…）+ 订阅套餐 token 额度实测",
     "excerpt": "generatedAt 2026-12-02 / siteUpdatedAt 2026-12-22；boards: aa_intelligence_index_v5_1(98 configs, snapshot 12-22), "
                "aa_coding_agent_index_v2_1, terminal_bench_v4_1(tbench.ai, 12-20), aa_terminal_bench_v4_1, arena_code_current(arena.ai HF, 12-21), "
                "arena_agent_mode_current, open_design_arena_current, vals_vibe_code_v1_1_1(12-21), vals_programbench_v1(12-21)；"
                "points: 121 个订阅套餐×模型的月 token 实测（monthly_yi）、真实混合单价 real_usd_per_mtok = 订阅价÷月token、折扣系数 d=月费÷API等值。",
     "tags": "benchmark,subscription,dataset,real-api-pricing"},
    {"platform": "benchmark", "url": "https://aiplandiff.com/zh/usage-limits",
     "title": "AI Plan Diff（12-16 更新）：ChatGPT / Claude / Gemini 各套餐每月 token 估算",
     "excerpt": "Claude Pro $20 30.5 亿 tok（Opus 5.5）/ Max $100 183 亿 / Ultra $200 315 亿；ChatGPT Plus $20 15.2 亿（Sol）/ Pro 100 152 亿 / Pro 200 303 亿；"
                "Google AI Pro $19.99 7.1 亿（Neon）/ Ultra 5x $99.99 43.3 亿 / Ultra 20x $199.99 142 亿；口径＝进度条反推 ×4 周，缓存读取占比 ChatGPT/Claude 97%、Gemini 90%。",
     "tags": "subscription,quota,benchmark"},
    {"platform": "news", "url": "https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x",
     "title": "SemiAnalysis（12-03）：订阅额度 API 等值——Claude Ultra $11,726/月（58.6×）、Google AI Ultra 20x $10,436（52.2×）、ChatGPT Pro 200 $4,484（22.4×）",
     "excerpt": "按 API 标价折算月额度价值；换旗舰模型会缩水（Claude Ultra→Fable 5.2 仅 12.3×、Google Ultra→Carbon 17.4×）；"
                "OpenAI 11-26 修复计费后 Pro 档降 25%~44%；各家均不公布 token 数，全部为进度条反推。",
     "tags": "subscription,benchmark,semianalysis"},
]
have_url = {s.get("url"): s for s in b["sources"]}
for s in NEW_SOURCES:
    old = have_url.get(s["url"])
    if old is not None:
        old.update({"captured_at": TODAY, **s})
    else:
        b["sources"].append({"captured_at": TODAY, **s})

b["_meta"]["captured_at"] = TODAY
b["_meta"]["last_updated"] = TODAY
TAG = ("2026-12-23b 口径升级：① 榜单扩容至 9 个新榜（tokenews/Real API Pricing configurations）：AA v5.1 智能指数(27/66)、AA Coding Agent v2.1(30)、"
       "TerminalBench 4.1(42)、AA TerminalBench 4.1(31)、Arena Code WebDev(53)、Arena Agent Overall(48)、OpenDesign Arena(22)、"
       "Vals VibeCode 1.1.1(44)、Vals ProgramBench(32)；替换旧 AA v4.2 与 AA-Coding-Index；"
       "② 御三家改为订阅口径：subscription_quota.json 记录 plan×model 月 token 实测与折扣系数 d，plan_equiv = API 挂牌×7.1×d 重算，"
       "task_cost 增 sub_* 字段；③ plans 表补 OpenAI/Google 套餐与额度。")
if TAG not in (b["_meta"].get("note") or ""):
    b["_meta"]["note"] = (b["_meta"].get("note") or "") + "\n" + TAG

json.dump(b, open("baseline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
con.commit()
con.close()
print("baseline benchmarks", len(b["benchmarks"]), "prices", len(b["prices"]), "plans", len(b["plans"]))
