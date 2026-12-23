# -*- coding: utf-8 -*-
import io

p = "generate_master.py"
s = io.open(p, encoding="utf-8").read()
a = "性价比之王：1/10 价买 95% 能力；SWE-bench 92.0%；每元百万 token 能力仍最高（49.3/¥2.8）；MiniMax M3.1 Flash（49.1/¥4）能力几乎打平（Δ 0.2，CI 大幅重叠）但贵 43% → **「能力并列、每元能力仍是本档最好」**；"
b = "性价比档：SWE-bench 92.0%；**43.6 分 / ¥2.8（15.6 分/元）**——每元能力被 MiMo-V2.6-Flash（44.0/¥2，22.0）与 Qwen3.8-Flash-Next（45.3/¥2.7，16.8）超过；MiniMax M3.1 Flash（46.2/¥4）能力高 2.6 分但贵 43%；"
assert s.count(a) == 1
s = s.replace(a, b)
a2 = "ChatGPT Plus $20→GPT-6.2 Sol 15.2 亿"
b2 = "ChatGPT Plus $20→15.2 亿 tok/月（GPT-6.2 Sol）"
assert s.count(a2) == 1
s = s.replace(a2, b2)
io.open(p, "w", encoding="utf-8").write(s)
print("ok")
