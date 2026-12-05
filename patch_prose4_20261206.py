# -*- coding: utf-8 -*-
"""2026-12-06 prose pass 4: clear the remaining stale scalars flagged by _stale_sweep."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "generate_master.py")
s = open(SRC, encoding="utf-8").read()

PAIRS = [
    ("Fable 5.2（60.61）以 64.9 分居首，**Gemini 4 Neon（58.49）第 3、GPT-6.2 Astra 第 4**",
     "Fable 5.2（60.56）以 65.2 分居首，**Gemini 4 Neon（58.39）第 3、GPT-6.2 Astra 第 4**"),
    ("（51.4/49.7/37.3/38.0）——**Agent 38.0 高于 Qwen3.8 Max（34.3）与 GLM-5.3（35.2），Coding 37.3 略低于 GLM-5.3 的 37.7 但高于 Qwen3.8 Max 的 36.1**",
     "（51.1/49.4/37.3/37.9）——**Agent 37.9 高于 Qwen3.8 Max（34.3）与 GLM-5.3（35.1），Coding 37.3 略低于 GLM-5.3 的 37.6 但高于 Qwen3.8 Max 的 36.0**"),
    ("**比同价的 GPT-6 Sol（46.4，第 38）高 6.3 分**",
     "**比同价的 GPT-6 Sol（46.8，第 39）高 6.3 分**"),
    ("llm-stats #23（49.8/48.4/36.7/37.5）——**Agent 37.5 反超 GLM-5.3（35.2）与 Qwen3.8 Max（34.3）**，Coding 36.7 与 GLM-5.3（37.7）接近",
     "llm-stats #22（49.9/48.8/36.9/37.5）——**Agent 37.5 反超 GLM-5.3（35.1）与 Qwen3.8 Max（34.3）**，Coding 36.9 与 GLM-5.3（37.6）接近"),
    ("llm-stats 12/06 板 46.0/46.7/34.8/36.2（#47），**Reasoning 46.7 反超自家 GPT-6 Sol（42.6），Coding 34.8 亦高于 GPT-6 Sol（31.7）**",
     "llm-stats 12/06 板 45.9/46.7/35.0/36.2（#48），**Reasoning 46.7 反超自家 GPT-6 Sol（42.4），Coding 35.0 亦高于 GPT-6 Sol（31.7）**"),
    ("（49.3/¥2.8）；MiniMax M3.1 Flash（49.2/¥4）与之打平（−0.1 分，CI 大幅重叠）但贵 43% → **「能力接近、每元能力仍是本档最好」**",
     "（49.6/¥2.8）；MiniMax M3.1 Flash（49.6/¥4）完全打平（Δ 0.0，CI 大幅重叠）但贵 43% → **「能力并列、每元能力仍是本档最好」**"),
    ("**综合分（48.1）仍高于 Grok 4.7（45.7）**，差距收窄至 **2.4**",
     "**综合分（48.2）仍高于 Grok 4.7（46.2）**，差距收窄至 **2.0**"),
    ("llm-stats 12/06 板 #60（43.40/42.05/31.99/30.54）→ 接入后综合 45.1，**比同门 MiMo-V2.6-Pro（49.7）低 4.6 分**，差距主要在 Coding（32.1 vs 36.9）",
     "llm-stats 12/06 板 #61（43.40/42.05/31.99/30.54）→ 接入后综合 45.4，**比同门 MiMo-V2.6-Pro（50.0）低 4.6 分**，差距主要在 Coding（32.0 vs 36.8）"),
    ("（12/06 板，全池第 30）", "（12/06 板，全池第 29）"),
    ("GLM-5.4 官方 API 未开、无第三方分，暂列「待评级」",
     "GLM-5.4 **官方 API 12-02 已开放、¥8/¥28 与本节同价**，但 llm-stats 四维仍 null → 仍列「待评级」"),
    ("（仅核验机构，59.9）", "（仅核验机构，60.3）"),
]

for old, new in PAIRS:
    n = s.count(old)
    assert n == 1, (old[:60], n)
    s = s.replace(old, new, 1)
    print("ok:", old[:45])

open(SRC, "w", encoding="utf-8").write(s)
print("done")
