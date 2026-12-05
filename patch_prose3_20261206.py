# -*- coding: utf-8 -*-
"""2026-12-06 prose pass 3: add the 12/06 read-the-table note + change-log entry."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "generate_master.py")
lines = open(SRC, encoding="utf-8").read().split("\n")

NOTE = ('out.append("- 🟡 **读表提醒（12/06）**：本期触发的是**「新增模型」阈值**（2 个入池）；'
        '**能力分无一超 3**（最大 |Δ| = 1.8，muse-wonder 因 llm-stats Reasoning 由 40.88 掉到 35.25）、'
        '**14 家标准输出价零变动**。三点要点：① **llm-stats 板终于动了**（连续四次「板未动」后首次实质重标定）：'
        '全榜 456→462 条，在库 43 个模型四维**全部小幅变化**（幅度 0.04~0.63，TrueSkill 重定标），'
        '已整组替换为 2026-12-06 板（52 个模型：删 200 行 / 插 208 行，无僵尸行）；'
        '② **新入 2 个都有分有价，按境内外同一标准入池**：MiniMax M4（43.3，llm-stats #77）、'
        'Qwen4-35B-A3B（42.0，#83）—— 一个把 2.7T 压到 ¥20 输出价，一个把 1M 上下文开源压到 ¥2.4；'
        '③ **GLM-5.4 官方 API 12-02 开放**，¥8/¥2/¥28 **与 GLM-5.3 同价**，价格行已由渠道估价转官方 verified，'
        '但 llm-stats 四维仍 null → 仍「待评级」。另：**Anthropic 改订阅档**（Pro $20 / Max $100 / Ultra $200，'
        'API 挂牌价未动，plan_equiv 折算基准失效待重算）；**vals.ai SWE-bench Verified 已归档**（板期冻结 9/1，不再产生新分）。")')

idx = [i for i, l in enumerate(lines) if l.startswith('out.append(\'- 🟡 **读表提醒（12/02）**')]
assert len(idx) == 1
lines.insert(idx[0], NOTE)
print("inserted note at line", idx[0] + 1)

LOG = ('out.append(\'- **12/06 变更（日更；窗口 12/02→12/06 共 4 天；「新增模型」阈值触发 → 推送简报）**：'
       '① **llm-stats 在连续四次「板未动」后首次实质重标定**：三次 cachebuster 中 2 份字节一致（822,404B）、'
       '构建戳 **2026-12-05T20:30:54**，第 3 份（816,717B / 12-04 构建）弃用；全榜条目 456→**462**，'
       '在库 43 个模型四维**全部变化**（最大单维 Grok 4.6 Reasoning −0.46），按判据**整组替换为 2026-12-06 板**'
       '（52 个模型：删 200 行 / 插 208 行，benchmarks 346→354，无僵尸行）。'
       '② 🆕 **入池 2 个（境内外同一标准，均有第三方分 + 官方价目）**：**MiniMax M4**（12-03，2.74T/66B、'
       'MSA2 稀疏注意力、1M、¥5/¥0.3/¥20 → 43.3，llm-stats #77）、**Qwen4-35B-A3B**（12-04，Apache-2.0、35B/3B、'
       '¥0.4/¥0.02/¥2.4 → 42.0，llm-stats #83）；`minimax-m3` 与 `qwen3.8-27b` 的 is_latest 置 0，历史行保留。'
       '③ **GLM-5.4 官方 API 开放（12-02）**：官方价目 ¥8 入 / ¥2 缓存 / ¥28 出，与 GLM-5.3 同价；'
       '价格行由 Trae 渠道 `estimated` 改为官方 `standard`（先 DELETE 后 seed）；AA 侧有分（41.68 / $5.08 每任务）'
       '但 llm-stats 四维 null → 仍「待评级」。④ **订阅改版（只记档）**：Anthropic 拆成 Pro $20 / Max $100 / Ultra $200'
       '（Ultra 无 5 小时上限、每周 10× Pro、$200 API credits），API 挂牌价未动 → `plan_equiv` 的 k 基准失效，'
       '**留待按新档位重算（挂账）**。⑤ **只记档不入池**：Amazon Ergo 1.0（已记于 12/02）、Google MedGemma 2 '
       '26B-A4B/E4B（医疗垂类、无价目）、Claude Mythos Preview（仍未发布、无价目）、Muse Wonder Full'
       '（同站重复条目、无价目）、美团 LongCat-2.5（第 15 家、需授权）。⑥ **vals.ai SWE-bench Verified 已归档**：'
       '页面原文「Since performance on this benchmark has saturated, we no longer run this benchmark on new model '
       'releases」，板期冻结在 2026-09-01（Opus 5 97.00%），**后续不再期待增量**。⑦ 数据增量：model 54→56、'
       'price 120→124（+6 新行 / −2 旧行）、benchmark 346→354、plans 3→6、sources 380→385、signals 496→504；'
       '`task_cost.json` +3（M4 / Qwen4-35B-A3B / GLM-5.4，均 AA 实测）、`effort_tiers.json` +3（AA 各只给一档 → 仅锚点无线段）。'
       '⑧ **能力分无一超 3**（最大 |Δ| = 1.8：muse-wonder 因 llm-stats Reasoning 40.88→35.25）；'
       '头部普遍 +0.2~0.4 属**新增尾部模型后的 z 重锚定**，非能力变化；本轮触发的是「新增模型」阈值。\')')

idx2 = [i for i, l in enumerate(lines) if l.startswith("out.append('- **12/02 变更（日更")]
assert len(idx2) == 1
lines.insert(idx2[0] + 1, LOG)
print("inserted log at line", idx2[0] + 2)
open(SRC, "w", encoding="utf-8").write("\n".join(lines))
