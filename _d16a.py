# -*- coding: utf-8 -*-
import json
a = json.load(open('_ls_parsed_20261216.json', encoding='utf-8'))
b = json.load(open('_tmp_lsb.json', encoding='utf-8'))
c = json.load(open('_tmp_lsc.json', encoding='utf-8'))
old = json.load(open('_ls_parsed_20261213.json', encoding='utf-8'))


def key(rs):
    return [(r['model_id'], r.get('index_general'), r.get('index_reasoning'), r.get('index_code'),
             r.get('index_agents'), r.get('input_price'), r.get('output_price'), r.get('license'),
             r.get('release_date')) for r in rs]


print('a==b', key(a) == key(b), 'a==c', key(a) == key(c), 'len', len(a), len(old))
oi = {r['model_id'] for r in old}
ai = {r['model_id'] for r in a}
print('new ids:', [(i + 1, r['name'], r['organization'], r.get('index_general')) for i, r in enumerate(a) if r['model_id'] not in oi])
print('gone ids:', [r['name'] for r in old if r['model_id'] not in ai])
od = {r['model_id']: r for r in old}
ch = 0
F = ('index_general', 'index_reasoning', 'index_code', 'index_agents')
for r in a:
    o = od.get(r['model_id'])
    if not o:
        continue
    if any((o.get(f) or None) != (r.get(f) or None) for f in F):
        ch += 1
        if ch <= 20:
            print('chg', r['name'], [o.get(f) for f in F], '->', [r.get(f) for f in F])
print('models changed:', ch)
for r in a:
    o = od.get(r['model_id'])
    if o and (o.get('input_price'), o.get('output_price')) != (r.get('input_price'), r.get('output_price')):
        print('price chg', r['name'], o.get('input_price'), o.get('output_price'), '->', r.get('input_price'), r.get('output_price'))
