# -*- coding: utf-8 -*-
import json
rows = json.load(open('_ls_parsed_20261216.json', encoding='utf-8'))
ORG = {"anthropic", "openai", "xai", "google", "meta", "zhipu", "z-ai", "alibaba", "tencent",
       "deepseek", "moonshot", "bytedance", "xiaomi", "baidu", "minimax"}
print("=== tracked-org rows with release_date >= 2026-11-25 ===")
for i, r in enumerate(rows, 1):
    org = (r.get("organization") or "").strip().lower()
    rel = r.get("release_date") or ""
    if org in ORG and rel >= "2026-11-25":
        print("#%-4d %-30s %-34s %-10s rel=%s $%s/$%s lic=%s OVR=%s" % (
            i, r["name"][:30], r["model_id"][:34], org, rel, r.get("input_price"), r.get("output_price"),
            (r.get("license") or "-")[:14], r.get("index_general")))
print("\n=== any row mentioning seed / coze / turbo / doubao ===")
for i, r in enumerate(rows, 1):
    s = (r["name"] + " " + r["model_id"] + " " + (r.get("organization") or "")).lower()
    if any(k in s for k in ("seed", "coze", "doubao", "bytedance")):
        print("#%-4d %-30s %-34s rel=%s OVR=%s $%s/$%s" % (i, r["name"][:30], r["model_id"][:34], r.get("release_date"), r.get("index_general"), r.get("input_price"), r.get("output_price")))
print("\n=== rows mentioning minimax-m4 / highspeed ===")
for i, r in enumerate(rows, 1):
    s = (r["name"] + " " + r["model_id"]).lower()
    if "m4" in s or "highspeed" in s:
        print("#%-4d %-30s %-34s rel=%s OVR=%s $%s/$%s" % (i, r["name"][:30], r["model_id"][:34], r.get("release_date"), r.get("index_general"), r.get("input_price"), r.get("output_price")))
print("\n=== rows mentioning deepseek-v4.1 ===")
for i, r in enumerate(rows, 1):
    s = (r["name"] + " " + r["model_id"]).lower()
    if "v4.1" in s:
        print("#%-4d %-30s %-34s rel=%s OVR=%s $%s/$%s" % (i, r["name"][:30], r["model_id"][:34], r.get("release_date"), r.get("index_general"), r.get("input_price"), r.get("output_price")))
