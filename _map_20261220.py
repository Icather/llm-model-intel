# -*- coding: utf-8 -*-
import json
import sqlite3

oldb = json.load(open("baseline.json.bak_20261220", encoding="utf-8"))
DIMS = ["llm-stats-Overall", "llm-stats-Reasoning", "llm-stats-Coding", "llm-stats-Agent"]
o = {}
for x in oldb["benchmarks"]:
    if x["leaderboard"] in DIMS:
        o.setdefault(x["model_id"], {})[x["leaderboard"]] = x["value"]


def load(p):
    con = sqlite3.connect(p)
    d = {r[0]: r[1] for r in con.execute("select model_id, score from composite_scores")}
    con.close()
    return d


oc = load("llm_intel.db.bak_20261220_maint")
nc = load("llm_intel.db")
con = sqlite3.connect("llm_intel.db")
n = {}
for mid, lb, v in con.execute("select model_id, leaderboard, value from benchmarks where leaderboard like 'llm-stats-%'"):
    if lb in DIMS:
        n.setdefault(mid, {})[lb] = v
rank = {m: i + 1 for i, (m,) in enumerate(con.execute("select model_id from composite_scores order by score desc, model_id"))}
con.close()

ids = ["claude-fable-5-2", "claude-opus-5-5", "gemini-4-neon", "gemini-4-carbon", "gpt-6.2-astra",
       "gpt-6.3-astra", "gpt-6-astra", "claude-mythos-5-2", "claude-sonnet-5-5", "gpt-6.2-sol",
       "gpt-6.1-sol", "gpt-6-sol", "gpt-5.6-sol", "gpt-6.1-terra", "gpt-6-luna", "kimi-k3.1-pro",
       "kimi-k3", "ernie-5.5-flash", "deepseek-v4.1-flash", "deepseek-v4-pro", "deepseek-v4.1-flash-1214",
       "qwen3.8-max", "qwen4-max", "qwen4-35b-a3b", "qwen3.8-27b", "glm-5.3", "glm-5.3-flash",
       "hy4-preview", "hy4-flash", "hy3", "mimo-v2.6-pro", "mimo-v2.6-flash", "mimo-v2.5-pro",
       "minimax-m3.1-flash", "minimax-m4", "minimax-m3", "muse-spark-1-3", "muse-wonder",
       "muse-ember-1.1", "muse-ember", "doubao-2.1-pro", "grok-4.6", "grok-4.7", "gemini-3.7-flash",
       "gemini-3-8-flash", "gemini-3-pro", "gemini-4-hydrogen", "gemini-4-argon", "ernie-5.1",
       "deepseek-v4-flash", "deepseek-v4-flash-vision-exp"]


def q(d, m):
    if m not in d:
        return "na"
    return "/".join(("%.2f" % d[m][k]) if k in d[m] else "null" for k in DIMS)


for m in ids:
    ocv = ("%.1f" % oc[m]) if m in oc else "-"
    ncv = ("%.1f" % nc[m]) if m in nc else "-"
    print("%-27s comp %s->%s (#%d)  ls %s -> %s" % (m, ocv, ncv, rank.get(m, 0), q(o, m), q(n, m)))
