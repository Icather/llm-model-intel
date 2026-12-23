# -*- coding: utf-8 -*-
"""2026-12-23: add task_cost + effort_tiers entries for the new models."""
import json
import shutil

TODAY = "20261223"

# ---------- task_cost.json ----------
tc = json.load(open("task_cost.json", encoding="utf-8"))
m = tc["models"]
add_tc = {
    "claude-opus-5-6": {"cny": round(1.6224370061720166 * 7.1, 3), "usd": 1.6224370061720166,
                        "effort": "medium", "src": "aa-model-page", "est": False},
    "claude-sonnet-5-6": {"cny": round(0.7409643101756117 * 7.1, 3), "usd": 0.7409643101756117,
                          "effort": "medium", "src": "aa-model-page", "est": False},
    # no AA page for GPT-6.2 Cyber -> same token profile as the AA cost task, priced at $40/$200
    "gpt-6.2-cyber": {"cny": round(94.485 * 7.1, 3), "usd": 94.485,
                      "effort": None, "src": "estimated", "est": True},
    "kimi-k3.2-flash": {"cny": round(1.5424642104972146 * 7.1, 3), "usd": 1.5424642104972146,
                        "effort": "max", "src": "aa-model-page", "est": False},
}
for k, v in add_tc.items():
    if k in m:
        print("task_cost already has", k)
        continue
    m[k] = v
    print("task_cost +", k, v)

# update meta counters
meta = tc["_meta"]
meta["n_measured"] = sum(1 for v in m.values() if not v.get("est"))
meta["n_estimated"] = sum(1 for v in m.values() if v.get("est"))
if "2026-12-23" not in (meta.get("note") or ""):
    meta["note"] = (meta.get("note") or "") + (
        " 2026-12-23: +4 rows (claude-opus-5-6 / claude-sonnet-5-6 / kimi-k3.2-flash measured on AA; "
        "gpt-6.2-cyber estimated by the standard token profile at $40/$200 — AA has no page). "
        "gpt-ada has a composite score but NO public price -> deliberately no task_cost row and not plotted."
    )
json.dump(tc, open("task_cost.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("task_cost total:", len(m), "measured", meta["n_measured"], "est", meta["n_estimated"])

# ---------- effort_tiers.json ----------
shutil.copy("effort_tiers.json", "effort_tiers.json.bak_" + TODAY)
ef = json.load(open("effort_tiers.json", encoding="utf-8"))
em = ef["models"]

def build(slug, aa_name, default, rows):
    # rows: (effort, level, aa, cost_per_task)
    anchor_cost = [r[3] for r in rows if r[0] == default][0]
    anchor_aa = [r[2] for r in rows if r[0] == default][0]
    tiers = []
    for effort, level, aa, cost in rows:
        tiers.append({
            "effort": effort, "level": level, "aa": aa,
            "dy": round(aa - anchor_aa, 4),
            "xmul": round(cost / anchor_cost, 4),
            "out_tok": None,
            "cost_per_task": round(cost, 4),
            "anchor": effort == default,
        })
    return {"aa_name": aa_name, "aa_slug": slug, "aa_default": default, "anchor": default, "tiers": tiers}

OPUS56 = [
    ("low", 20, 58.707, 1.4431539012653907),
    ("medium", 30, 58.912, 1.6224370061720166),
    ("high", 40, 61.202, 2.198452817470491),
    ("xhigh", 50, 61.985, 3.4770609930777407),
    ("max", 60, 64.822, 11.557824559869363),
]
SONNET56 = [
    ("low", 20, 45.924, 0.5561813470750244),
    ("medium", 30, 49.066, 0.7409643101756117),
    ("high", 40, 54.25, 1.4245657091622699),
    ("xhigh", 50, 57.398, 2.829016964280915),
    ("max", 60, 59.14, 7.886194832494178),
]
for mid, slug, nm, default, rows in [
    ("claude-opus-5-6", "claude-opus-5-6", "Claude Opus 5.6", "medium", OPUS56),
    ("claude-sonnet-5-6", "claude-sonnet-5-6", "Claude Sonnet 5.6", "medium", SONNET56),
]:
    if mid in em:
        print("effort_tiers already has", mid)
        continue
    em[mid] = build(slug, nm, default, rows)
    print("effort_tiers +", mid, [round(t["dy"], 2) for t in em[mid]["tiers"]])
json.dump(ef, open("effort_tiers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("effort_tiers total:", len(em))
