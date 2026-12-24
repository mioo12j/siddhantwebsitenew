"""legnum.py name… : every finding with its numbers, one line each (box overlaps inside one title left out)"""
import json, sys
for n in sys.argv[1:]:
    try: d = json.load(open(f'work/shots/leg/{n}.json'))
    except Exception as e: print('##', n, e); continue
    d = d if isinstance(d, list) else d.get('bad', d.get('found', [])); seen = {}; print('##', n, len(d))
    for q in d:
        k = (q['kind'], q.get('t', '')[:26], q.get('with', '')[:36]); seen.setdefault(k, []).append(q)
    for (k, t, w), L in seen.items(): print('  ', k, '@', ','.join(str(q['at']) for q in L[:8]), '|', t, '| with' if w else '', w, '|', ' '.join(f"{q.get('part')}/{q.get('mean')}<{q.get('need')}" for q in L[:3]) if k == 'contrast' else '', L[0].get('el', '')[:30], 'fs', round(L[0]['fs']))
