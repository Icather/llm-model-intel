# -*- coding: utf-8 -*-
"""Fix the stale opening sentence of the Gemini 4 Carbon / Argon notes.

The master table's "定位" column falls back to notes[:40] for models that have no
hand-written POS entry, and both Gemini 4 rows are in that group -- so the "$2/$10"
prefix would contradict the price columns after the 12-01 step-up.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "baseline.json")
b = json.load(open(BASE, encoding="utf-8"))
models = {m["id"]: m for m in b["models"]}

OLD_C = "Google Gemini 4 代旗舰（10/28），11/21 入池。$2/$10；"
NEW_C = ("Google Gemini 4 代旗舰（10/28），11/21 入池。**$4/$20（12-01 起；引入期 $2/$10 已到期）**；")

OLD_A = "Gemini 4 代另一条旗舰（09/30），11/21 入池。$2/$10；"
NEW_A = ("Gemini 4 代另一条旗舰（09/30），11/21 入池。**$4/$20（12-01 起；引入期 $2/$10 已到期）**；")

c = models["gemini-4-carbon"]
if NEW_C not in (c.get("notes") or "") and OLD_C in (c.get("notes") or ""):
    c["notes"] = c["notes"].replace(OLD_C, NEW_C, 1)

a = models["gemini-4-argon"]
if NEW_A not in (a.get("notes") or "") and OLD_A in (a.get("notes") or ""):
    a["notes"] = a["notes"].replace(OLD_A, NEW_A, 1)

json.dump(b, open(BASE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for mid in ("gemini-4-carbon", "gemini-4-argon"):
    n = models[mid]["notes"]
    assert "$4/$20" in n, mid
    print(mid, "->", n[:60])
