# -*- coding: utf-8 -*-
import json
import re
import sqlite3

c = sqlite3.connect('llm_intel.db')
scored = {r[0] for r in c.execute("select model_id from composite_scores")}
tc = json.load(open('task_cost.json', encoding='utf-8'))['models']
print("scored without task_cost:", sorted(scored - set(tc)))
priced = {r[0] for r in c.execute("select distinct model_id from prices")}
print("scored without price:", sorted(scored - priced))
print("task_cost extras:", sorted(set(tc) - scored))
ef = json.load(open('effort_tiers.json', encoding='utf-8'))['models']
print("effort_tiers without score:", [k for k in ef if k not in scored], len(ef))
h = open('scatter_20261223.html', encoding='utf-8').read()
p = open('scatter_20261220.html', encoding='utf-8').read()
print("NaN/undef now", len(re.findall(r'\bNaN\b', h)), len(re.findall(r'\bundefined\b', h)),
      "prev", len(re.findall(r'\bNaN\b', p)), len(re.findall(r'\bundefined\b', p)))
print('"id": now', len(re.findall(r'"id":', h)), 'prev', len(re.findall(r'"id":', p)))
md = open('master_table_20261223.md', encoding='utf-8').read()
live = md.split('## 方法论与局限')[0]
print('None in live:', 'None' in live, 'NaN:', 'NaN' in live)
odd = [i for i, l in enumerate(md.split('\n'), 1) if l.count('**') % 2]
print('odd bold lines:', odd[:10], len(odd))
num = [l for l in md.split('\n') if l.startswith('|') and l.split('|')[1].strip().isdigit()]
print('numbered rows', len(num))
print('12/23 变更 count', md.count('12/23 变更'), '| 12/20 变更', md.count('12/20 变更'))
print('stale ptr 20261220 in md:', md.count('master_table_20261220'))
print('12/20 板 in POS region:', md.split('## 选型结论')[0].split('| 排名 |')[1].count('12/20 板'))
