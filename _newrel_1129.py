# -*- coding: utf-8 -*-
import json
new = json.load(open("_ls_parsed_20261129.json", encoding="utf-8"))
ORG = {"anthropic", "openai", "xai", "google", "meta", "zhipu ai", "alibaba cloud / qwen team",
       "tencent", "deepseek", "moonshot ai", "bytedance", "xiaomi", "baidu", "minimax"}
print("=== tracked-vendor entries released >= 2026-10-25 ===")
n = 0
for i, r in enumerate(new, 1):
    org = (r.get("organization") or "").strip().lower()
    rel = str(r.get("release_date") or "")
    if org in ORG and rel >= "2026-10-25":
        n += 1
        print("#%-4d %-28s %-24s rel=%s lic=%-12s $%s/$%s | %s/%s/%s/%s" % (
            i, r["name"][:28], org[:24], rel, (r.get("license") or "-")[:12],
            r.get("input_price"), r.get("output_price"),
            r.get("index_general"), r.get("index_reasoning"), r.get("index_code"), r.get("index_agents")))
print("count", n)
