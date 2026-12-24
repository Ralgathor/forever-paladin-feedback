# Most survival (damage taken and TMI, half each, against the start set) with threat above a floor.
# Slot by slot, 3 passes at most. A new item must increase the score by more than 0.002.
# Usage: POOL=<preraid|raid> FLOOR=<threat per sec> EFFECTS=<zzeffects list> python3 search_floor.py <tank dump> <start set> <new set>
# DELTA=<file of item ids> keeps only the items of the list as candidates. Needs /tmp/zztank (../../round/setup.sh).
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'matched_gear'))
from opt import d, by, pre_raid, ok_class, ilvl, st, SLOT_TYPE, ARMOR, WEAP, RANGED, lim_clash
WEAP[2] = WEAP[2] | {7}
dump, startf, tag = sys.argv[1], sys.argv[2], sys.argv[3]
FLOOR = float(os.environ['FLOOR']); IT = int(os.environ.get('ITERS', '2000'))
EFF = set(int(x) for x in open(os.environ['EFFECTS']))
pool = [it for it in d['items'] if pre_raid(it) and ok_class(it, 2) and 'randomSuffixOptions' not in it and ilvl(it) >= 45]
BAN = {2243, 22383}  # Hand of Edward the Odd, Sageblade: too hard to obtain for the default set
BAN |= {int(x) for x in os.environ.get('BAN', '').split(',') if x}  # BAN=<item ids>: more items to ignore
pool = [it for it in pool if it['id'] not in BAN]
if os.environ.get('DELTA'):
    DL = set(json.load(open(os.environ['DELTA']))); pool = [it for it in pool if it['id'] in DL]
cur = json.load(open(startf))
twoh = by.get(cur[14], {}).get('handType') == 4
def fits(it, s):
    t = it.get('type')
    if s < 14: return t == SLOT_TYPE[s]
    if s == 14: return t == 13 and it.get('handType') in (1, 2) and it.get('weaponType') not in (5, 7)
    if s == 15: return t == 13 and it.get('weaponType') == 7
    return t == 14
W = {0: .5, 1: .5, 2: 1, 3: .2, 9: .3, 17: .8, 22: 1.2, 23: .8, 24: .3, 25: 1.5, 26: 1.2, 27: .06, 28: .06, 14: .2, 5: .2}
WS = {2: 1, 27: .1, 28: .1, 22: 1.5, 25: .5, 26: .42, 23: .2, 24: .38, 1: .6, 21: .5}
def val(it, w): return sum(w.get(k, 0) * v for k, v in st(it).items())
def run(sets, iters=IT):
    jobs = [{'file': dump, 'items': s, 'iters': iters} for s in sets]
    n = 4; parts = [jobs[i::n] for i in range(n)]; procs = []
    for p in parts:
        if not p: continue
        fi = tempfile.mktemp(suffix='.json'); json.dump(p, open(fi, 'w'))
        procs.append((subprocess.Popen(['/tmp/zztank', fi, fi + '.out']), fi))
    res = [None] * len(jobs)
    for i, (pr, fi) in enumerate(procs):
        pr.wait(); r = json.load(open(fi + '.out'))
        for j, x in enumerate(r): res[i + j * n] = x
    return res
ref = run([cur])[0]
def score(r):
    s = 0.5 * ref['dtps'] / r['dtps'] + 0.5 * ref['tmi'] / r['tmi']
    if r['tps'] < FLOOR: s -= 5 * (FLOOR - r['tps']) / FLOOR
    return s
def name(i): return by[i]['name'] if i in by else '-'
print('START', tag, json.dumps(ref), flush=True)
base = ref
for p in range(3):
    changed = False
    for s in range(17):
        used = set(cur)
        C = [it for it in pool if fits(it, s) and it['id'] not in used and not lim_clash(cur, s, it['id'])]
        L = sorted(C, key=lambda it: -val(it, W))[:8] + sorted(C, key=lambda it: -val(it, WS))[:8]
        L += [it for it in C if it['id'] in EFF and it.get('itemEffects')]
        L += sorted(C, key=lambda it: -st(it).get(5, 0))[:3]  # spell damage: threat, and the Seal of Fury shield
        if s == 14: L += [it for it in C if ilvl(it) >= 60]  # all weapons of a high item level
        if os.environ.get('DELTA'): L = C
        seen = set(); L = [it for it in L if not (it['id'] in seen or seen.add(it['id']))]
        if not L: continue
        res = run([cur[:s] + [it['id']] + cur[s+1:] for it in L])
        bi, br = max(zip(L, res), key=lambda z: score(z[1]))
        if score(br) > score(base) + 0.002:
            print('SLOT', p, s, name(cur[s]), '->', bi['name'], round(score(base), 4), '->', round(score(br), 4), 'tps', round(br['tps']), 'dtps', round(br['dtps'], 1), 'tmi', round(br['tmi'], 2), flush=True)
            cur[s] = bi['id']; base = br; changed = True
    if not changed: break
fin = run([json.load(open(startf)), cur], 10000)
print('FINAL start', json.dumps(fin[0])); print('FINAL new', json.dumps(fin[1]))
print('SET', json.dumps(cur)); print('SETNAMES', ' ; '.join(name(i) for i in cur), flush=True)
json.dump(cur, open(tag, 'w'))
