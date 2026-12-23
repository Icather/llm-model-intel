# -*- coding: utf-8 -*-
"""2026-12-23b: generate_master.py structural changes —
   (a) 排名表价格列: 御三家显示订阅月费（入门套餐），其余显示 API 输出价；表头与口径说明改写
   (b) 新增「订阅套餐与订阅 token 额度」章节（读 subscription_quota.json）
   (c) 待评级引言改写
"""
import io
import json

SRC = "generate_master.py"
s = io.open(SRC, encoding="utf-8").read()
sub = json.load(open("subscription_quota.json", encoding="utf-8"))


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, "expected %d got %d for: %s" % (count, n, old[:90])
    s = s.replace(old, new)


# ---- (0) load subscription_quota early (SUB_ENTRY used by row rendering) ----
_LOAD = '''
_SUB_F = os.path.join(HERE, "subscription_quota.json")
_SUB = json.load(open(_SUB_F, encoding="utf-8")) if os.path.exists(_SUB_F) else None
SUB_ENTRY = (_SUB or {}).get("entry_plan", {})
'''
rep("# ---- main rows ----", _LOAD + "# ---- main rows ----")

# ---- (0b) query: add vendor_id ----
rep("SELECT c.model_id, m.name, v.name_zh vendor, m.tier, c.score, c.ci_low,",
    "SELECT c.model_id, m.name, v.name_zh vendor, m.tier, m.vendor_id, c.score, c.ci_low,")

# ---- (1) header note ----
rep('f"区间 = 95% 置信带 ｜ n = 参与加权榜数 ｜ 价 = 输出价 ¥/百万 token")',
    'f"区间 = 95% 置信带 ｜ n = 参与加权榜数 ｜ 价格：御三家=订阅月费（¥/月），其余=API 输出价 ¥/百万 token")')

rep('out.append("> 🔴 **两个价格列不可跨模型横比**：**订阅折算**列只填境外模型（月费 ÷ 满额度 API 等值，"',
    'out.append("> 🔴 **两列口径不同、不可跨厂商横比**：**订阅折算 ¥/M** 列只填 Anthropic / OpenAI / Google——＝挂牌价 × d，d＝月费 ÷ 该套餐月 token 额度的 API 等值（月 token 取 tokenews / AI Plan Diff 实测推算，见下方「订阅套餐」表），是**用满额度时的边际单价**；"')
rep('"= 挂牌价 × k，k 见方法论）；**API 价**列是国内按量挂牌价 / 境外无订阅可折算者（xAI、Meta）的原始价。"',
    '"**价格**列对这三家显示**订阅月费 ¥/月**（入门可用套餐），其余厂商显示 API 输出挂牌价 ¥/百万 token。"')
rep('"订阅折算价是「用满额度」的**边际成本**，不是「Claude 比 GLM 便宜」的证据。")',
    '"2026-12-23 起御三家的成本**一律按订阅口径读**（本表与散点图横轴），API 挂牌价不再作为它们的比较依据，仅作对照列在下方订阅表。订阅折算只对「额度用满」成立，不是「Claude 比 GLM 便宜」的证据。")')

# ---- (2) table header ----
rep('out.append("| 排名 | 模型 | 厂商 | 档位 | 能力分 | 95%CI | n | 输出价·订阅折算 | 输出价·API | 多模态 | 开源 | 许可 | 定位 |")',
    'out.append("| 排名 | 模型 | 厂商 | 档位 | 能力分 | 95%CI | n | 订阅折算 ¥/M | 价格（御三家=月费；其余=API） | 多模态 | 开源 | 许可 | 定位 |")')

# ---- (3) row rendering ----
old_row = '''    price = fmt_price(r["output_per_m"], r["currency"])
    plan = "%.2f" % r["plan_out"] if r["plan_out"] is not None else "—"'''
new_row = '''    price = fmt_price(r["output_per_m"], r["currency"])
    plan = "%.2f" % r["plan_out"] if r["plan_out"] is not None else "—"
    if r["vendor_id"] in ("anthropic", "openai", "google"):
        _ep = SUB_ENTRY.get(mid)
        if _ep:
            price = "¥%d/月" % round(_ep["fee_usd"] * 7.1)'''
rep(old_row, new_row)

# ---- (4) subscription section, inserted before unrated lane ----
SUB_BLOCK = '''
# ---- subscription plans & token allowances (Anthropic / OpenAI / Google) ----
if _SUB:
    _sub = _SUB
    out.append("")
    out.append("## 订阅套餐与订阅 token 额度（Anthropic / OpenAI / Google）")
    out.append("")
    out.append("> 厂商**不公布**订阅含多少 token；表中月 token 为第三方实测/推算（tokenews / Real API Pricing；"
               "AI Plan Diff 同源）：进度条反推 ×4 周，缓存读取占比 ChatGPT/Claude 97%、Gemini 90%。"
               "**d ＝ 月费 ÷ 额度 API 等值**（越小＝补贴越狠）；真实混合单价 ＝ 月费 ÷ 月 token。"
               "额度用满才成立，用不满时单价按比例上升。置信度与样本日见 `subscription_quota.json`。")
    out.append("")
    out.append("| 套餐 | 厂商 | 月费 $ | 月费 ¥ | 实测月 token（主力模型） | 真实混合单价 $/M | d | 置信度 | 样本日 |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    _seen = set()
    for _p in _sub["points"]:
        _k = (_p["plan_id"], _p["model_id"])
        if _k in _seen:
            continue
        _seen.add(_k)
    for _pm in _sub["_meta"]["plans"]:
        _pid = _pm["plan_id"]
        _rows = [x for x in _sub["points"] if x["plan_id"] == _pid]
        _rows.sort(key=lambda x: -x["monthly_yi"])
        _main = _rows[:2]
        _tok = "；".join("%s %.1f亿" % (x["model_id"], x["monthly_yi"]) for x in _main) or "—"
        _real = " / ".join("%.4f" % x["real_usd_per_mtok"] for x in _main[:1]) or "—"
        _d = " / ".join("%.2f%%" % (x["d"] * 100) for x in _main[:1]) or "—"
        _conf = _main[0]["confidence"] if _main else "—"
        _date = (_main[0]["data_date"] or "")[:10] if _main else "—"
        out.append("| %s | %s | %.2f | %.0f | %s | %s | %s | %s | %s |" % (
            _pm["name"], _pm["vendor_id"].capitalize(), _pm["fee_usd"], _pm["fee_cny"], _tok, _real, _d, _conf, _date))
    out.append("")
    out.append("**逐模型入门档（订阅口径）**：入门档＝该模型可用套餐中月费最低者；无直接实测的模型沿用同厂入门档均值并标 ≈。")
    out.append("")
    out.append("| 模型 | 入门套餐 | 月费 $ | 月 token（亿） | 真实混合单价 $/M | d | 订阅折算输出价 ¥/M | API 挂牌输出价 $/M | 依据 |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for _mid in sorted(SUB_ENTRY):
        _e = SUB_ENTRY[_mid]
        _api = None
        for _mr in con.execute("SELECT output_per_m FROM prices WHERE model_id=? AND scenario='standard' AND currency='USD' LIMIT 1", (_mid,)):
            _api = _mr[0]
        _pe = None
        for _mr in con.execute("SELECT output_per_m FROM prices WHERE model_id=? AND scenario='plan_equiv' LIMIT 1", (_mid,)):
            _pe = _mr[0]
        out.append("| %s | %s | %.2f | %.2f | %.4f | %.2f%% | %s | %s | %s · %s |" % (
            _mid, _e["plan_name"], _e["fee_usd"], _e["monthly_yi"], _e["real_usd_per_mtok"], _e["d"] * 100,
            ("%.2f" % _pe) if _pe is not None else "—",
            ("%g" % _api) if _api is not None else "—",
            _e["confidence"], (_e["data_date"] or "")[:10]))
    out.append("")
    out.append("> 无直接订阅样本的模型（按同厂入门档均值估算 d）：claude-mythos-5-2、gemini-3.7-flash、gemini-3-pro、gemini-helium 等；"
               "gpt-6.2-cyber / gpt-ada 不在任何消费级订阅内（受限访问），不参与订阅折算。")

'''
anchor = "# ---- unrated lane (in DB but no composite score -> cannot be ranked) ----"
rep(anchor, SUB_BLOCK + anchor)

# ---- (5) unrated intro rewrite ----
i = s.find('out.append("> 没有可信的能力分就不给纵轴')
j = s.find('\n', i)
old_line = s[i:j]
new_line = ('out.append("> 没有可信的能力分就不给纵轴——塞进图里等于编造。待 llm-stats / AA / 其它榜覆盖、或经专项评估确认后补入。"\n'
            '               "🆕 **12-23 榜单扩容后，GLM-5.4（AA v5.1 智能指数等 6 榜）、Hy4（7 榜）、Kimi K3.2 Flash（4 榜）均由待评级转入排名**——"\n'
            '               "此前只查 llm-stats 四维故长期挂待评级；**现只剩 Hy4 preview 轻量版**（无 API 定价、无任何第三方分）留此列。")')
s = s[:i] + new_line + s[j:]

io.open(SRC, "w", encoding="utf-8").write(s)
print("gen_master_b patched OK")
