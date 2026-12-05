# -*- coding: utf-8 -*-
"""2026-12-06: add AA per-task cost + effort entries for the three new/updated models."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TC = os.path.join(HERE, "task_cost.json")
ET = os.path.join(HERE, "effort_tiers.json")
USD_CNY = 7.1

NEW_TASK = {
    "minimax-m4": {"usd": 1.7372760684669335, "effort": "max"},
    "qwen4-35b-a3b": {"usd": 0.5523201843163653, "effort": "high"},
    "glm-5.4": {"usd": 5.082486405093092, "effort": "max"},
}

t = json.load(open(TC, encoding="utf-8"))
for mid, v in NEW_TASK.items():
    t["models"][mid] = {"cny": round(v["usd"] * USD_CNY, 3), "usd": v["usd"],
                        "effort": v["effort"], "src": "aa-model-page", "est": False}
t["_meta"]["n_measured"] = sum(1 for v in t["models"].values() if not v.get("est"))
t["_meta"]["n_estimated"] = sum(1 for v in t["models"].values() if v.get("est"))
t["_meta"]["note"] = (t["_meta"]["note"].split(" ｜ 2026-12-06")[0]
                      + " ｜ 2026-12-06 新增：MiniMax M4（$1.737 / max）、Qwen4-35B-A3B（$0.552 / high）、"
                        "GLM-5.4（$5.082 / max），均为 AA 模型页实测值，非推算。")
json.dump(t, open(TC, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

e = json.load(open(ET, encoding="utf-8"))
NEW_TIER = {
    "minimax-m4": ("MiniMax M4", "minimax-m4", "max", 60, 46.698, 1.7372760684669335),
    "qwen4-35b-a3b": ("Qwen4 35B A3B", "qwen4-35b-a3b", "high", 40, 24.715, 0.5523201843163653),
    "glm-5.4": ("GLM-5.4", "glm-5.4", "max", 60, 41.682, 5.082486405093092),
}
for mid, (nm, slug, eff, lvl, aa, cost) in NEW_TIER.items():
    e["models"][mid] = {
        "aa_name": nm, "aa_slug": slug, "aa_default": eff, "anchor": eff,
        "tiers": [{"effort": eff, "level": lvl, "aa": aa, "dy": 0.0, "xmul": 1.0,
                   "out_tok": None, "cost_per_task": cost, "anchor": True}],
    }
e["_meta"]["mapped"] = len(e["models"])
e["_meta"]["source"] = (e["_meta"]["source"].split(" ; 2026-12-02")[0]
                        + " ; 2026-12-02: Carbon/Argon cost_per_task rebased x2 (12-01 list price step-up); xmul unchanged"
                        + " ; 2026-12-06: MiniMax M4 / Qwen4-35B-A3B / GLM-5.4 added — AA lists a single effort"
                          " level for each, so they are anchor-only (no ladder)")
json.dump(e, open(ET, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("task_cost models:", len(t["models"]), "measured", t["_meta"]["n_measured"])
print("effort models:", len(e["models"]))
