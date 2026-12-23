# -*- coding: utf-8 -*-
import json

old = json.load(open('_ls_parsed_20261220.json', encoding='utf-8'))
new = json.load(open('_ls_parsed_20261223_b.json', encoding='utf-8'))
do = {r['model_id']: r for r in old}
dn = {r['model_id']: r for r in new}
F = ['index_general', 'index_reasoning', 'index_code', 'index_agents']
ids = ['claude-fable-5', 'claude-fable-5-1', 'claude-fable-5-2', 'claude-haiku-5-5', 'claude-mythos-5-2', 'claude-opus-5', 'claude-opus-5-5', 'claude-sonnet-5-5',
       'claude-opus-5-6', 'claude-sonnet-5-6', 'gpt-ada', 'gpt-6.2-cyber', 'gpt-6.3-astra-law',
       'deepseek-v4.1-flash-1017', 'deepseek-v4-pro-0813', 'deepseek-v4-flash-0731', 'deepseek-v4-flash-vision-exp', 'deepseek-v4.1-flash-1214', 'seed-2.1-pro',
       'ernie-5.5-flash-preview', 'gemini-3.8-flash', 'gemini-3-pro-preview', 'gemini-3.7-flash', 'gemini-4-argon', 'gemini-4-carbon', 'gemini-4-hydrogen', 'gemini-4-neon',
       'glm-5.3', 'glm-5.3-flash', 'gpt-5.6-sol', 'gpt-6-astra', 'gpt-6-luna', 'gpt-6-sol', 'gpt-6.1-sol', 'gpt-6.1-terra', 'gpt-6.2-sol', 'gpt-6.2-astra', 'gpt-6.3-astra',
       'grok-4.6', 'grok-4.7', 'hy3', 'hy4-flash', 'kimi-k3', 'kimi-k3.1-pro', 'mimo-v2.5-pro', 'mimo-v2.6-flash', 'mimo-v2.6-pro', 'minimax-m3', 'minimax-m3.1-flash', 'minimax-m4',
       'muse-ember-1.0', 'muse-ember-1.1', 'muse-spark-1.3', 'muse-wonder', 'muse-wonder-1.0', 'qwen3.8-27b', 'qwen3.8-flash-next', 'qwen3.8-max', 'qwen4-35b-a3b', 'qwen4-max',
       'muse-glimmer-1.5-30b', 'gemini-helium']
for i in ids:
    o = do.get(i)
    n = dn.get(i)
    if o is None:
        print("%-32s NEW ON BOARD %s" % (i, [n.get(f) for f in F]))
        continue
    if n is None:
        print("%-32s GONE" % i)
        continue
    d = [(n.get(f) or 0) - (o.get(f) or 0) for f in F]
    print("%-32s %s -> %s  d=%s" % (i, [o.get(f) for f in F], [n.get(f) for f in F], ["%+.2f" % x for x in d]))

# rank of tracked in new board
print("\n=== new board ranks for tracked ===")
for i, r in enumerate(new, 1):
    if r['model_id'] in ids:
        print("#%-4d %-30s O=%s" % (i, r['model_id'], r.get('index_general')))
