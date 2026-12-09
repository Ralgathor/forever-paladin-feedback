"""Turn the wowsims finite differences into Sixty Upgrades equivalency points (Forever units)."""
import json, os, csv

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get('ZW_SRC', HERE)  # raw results of run.sh (ZW_OUT files)
OUT = os.path.dirname(HERE)
os.makedirs(OUT, exist_ok=True)

# Size of one step in Sixty Upgrades units (Forever: hit, crit, haste, expertise, dodge, parry, block in %).
STEP = {'strength': 40, 'agility': 40, 'intellect': 40, 'spirit': 40, 'spellDamage': 40, 'holyDamage': 40,
        'attackPower': 80, 'hit': 2, 'hit_above': 2, 'crit': 2, 'haste': 2, 'expertise': 2, 'expertise_above': 2,
        'mp5': 10, 'dps': 5, 'stamina': 40, 'defense': 20, 'dodge': 2, 'parry': 2, 'block': 2, 'blockValue': 20,
        'armor': 300, 'healing': 40}
ORDER = ['strength', 'agility', 'stamina', 'intellect', 'spirit', 'attackPower', 'spellDamage', 'holyDamage', 'healing',
         'mp5', 'hit', 'crit', 'haste', 'expertise', 'dps', 'armor', 'defense', 'dodge', 'parry', 'block', 'blockValue']


def load(sp):
    return json.load(open(f'{SRC}/{sp}.json'))


def per_unit(d, metric):
    return {k: r[metric] / STEP[k] for k, r in d['rows'].items()}


def clean(w, ref, keep=None, floor=0.02):
    out = {}
    for k in ORDER:
        if k not in w or (keep and k not in keep):
            continue
        v = w[k] / w[ref]
        if abs(v) >= floor:
            out[k] = round(v, 2)
    return out


points, meta = {}, {}

# Retribution (default Unsealed Wrath build) and Holy Shock Ret: DPS.
for sp, name in [('ret', 'Ret Paladin DPS (Forever 4 Dec)'), ('shock', 'Holy Shock Ret DPS (Forever 4 Dec)')]:
    d = load(sp); w = per_unit(d, 'dps')
    # The gear is at the melee hit cap: use the value of hit below the cap (the loss of 2%).
    pts = clean(w, 'strength', keep=[k for k in ORDER if k not in ('stamina', 'healing', 'armor', 'defense', 'dodge', 'parry', 'block', 'blockValue')])
    points[sp] = {'name': name, 'stats': pts}
    meta[sp] = dict(base=d['base']['dps'], hit_above=round(w['hit_above'] / w['strength'], 2),
                    exp_above=round(w['expertise_above'] / w['strength'], 2))

# Protection: threat (TPS, Strength = 1) and survival (damage taken, Stamina = 1 by effective health).
d = load('prot'); t = per_unit(d, 'tps')
points['prot_threat'] = {'name': 'Prot Paladin threat (Forever 4 Dec)',
                         'stats': clean(t, 'strength', keep=['strength', 'agility', 'attackPower', 'spellDamage', 'holyDamage', 'hit', 'crit', 'haste', 'expertise', 'dps', 'block'])}
dt = d['base']['dtps']; hp = d['health']; hps = d['hp_per_sta']
surv = {k: (-r['dtps'] / STEP[k] / dt) / (hps / hp) for k, r in d['rows'].items()}
surv['stamina'] = 1.0
points['prot_survival'] = {'name': 'Prot Paladin survival (Forever 4 Dec)',
                           'stats': clean(surv, 'stamina', keep=['stamina', 'agility', 'strength', 'armor', 'defense', 'dodge', 'parry', 'block', 'blockValue', 'hit', 'expertise', 'crit', 'haste'])}
meta['prot'] = dict(tps=d['base']['tps'], dtps=dt, health=hp, hp_per_sta=hps,
                    hit_above=round(t['hit_above'] / t['strength'], 2))

# Protection with the wowsims Balanced BiS default of 7 December 2026 (harder raid boss, shared tank healing model).
d = load('prot_bis'); t = per_unit(d, 'tps')
points['prot_bis_threat'] = {'name': 'Prot Paladin threat BiS (Forever 4 Dec)',
                             'stats': clean(t, 'strength', keep=['strength', 'agility', 'attackPower', 'spellDamage', 'holyDamage', 'hit', 'crit', 'haste', 'expertise', 'dps', 'block'])}
dt = d['base']['dtps']; hp = d['health']; hps = d['hp_per_sta']
surv = {k: (-r['dtps'] / STEP[k] / dt) / (hps / hp) for k, r in d['rows'].items()}
surv['stamina'] = 1.0
points['prot_bis_survival'] = {'name': 'Prot Paladin survival BiS (Forever 4 Dec)',
                               'stats': clean(surv, 'stamina', keep=['stamina', 'agility', 'strength', 'armor', 'defense', 'dodge', 'parry', 'block', 'blockValue', 'hit', 'expertise', 'crit', 'haste'])}
meta['prot_bis'] = dict(tps=d['base']['tps'], dtps=dt, health=hp, hp_per_sta=hps,
                        hit_above=round(t['hit_above'] / t['strength'], 2), exp_above=round(t['expertise_above'] / t['strength'], 2))

# Holy: healing per sec. +1 "damage and healing" = +1 healing power, so spellDamage carries the healing value.
d = load('holy'); h = per_unit(d, 'hps')
hp_w = {k: v for k, v in h.items() if k != 'healing'}
points['holy'] = {'name': 'Holy Paladin healing (Forever 4 Dec)', 'stats': clean(hp_w, 'spellDamage', keep=['spellDamage', 'intellect', 'spirit', 'mp5', 'crit', 'haste'])}
meta['holy'] = dict(hps=d['base']['hps'], oom=d['base']['oom'], healing_vs_sd=round(h['healing'] / h['spellDamage'], 3))

FILES = {'ret': 'retribution', 'shock': 'retribution-holy-shock', 'prot_threat': 'protection-threat',
         'prot_survival': 'protection-survival', 'prot_bis_threat': 'protection-bis-threat',
         'prot_bis_survival': 'protection-bis-survival', 'holy': 'holy'}
for k, f in FILES.items():
    json.dump({'points': [points[k]]}, open(f'{OUT}/paladin-{f}.json', 'w'), indent=2)
json.dump({'points': [points[k] for k in FILES]}, open(f'{OUT}/paladin-all-specs.json', 'w'), indent=2)

with open(f'{OUT}/paladin-statweights.csv', 'w', newline='') as fh:
    wr = csv.writer(fh)
    wr.writerow(['stat'] + [points[k]['name'] for k in FILES])
    for s in ORDER:
        row = [points[k]['stats'].get(s, '') for k in FILES]
        if any(x != '' for x in row):
            wr.writerow([s] + row)

from urllib.parse import urlencode
links = {k: 'https://sixtyupgrades.com/forever/ep/import?' + urlencode({'name': points[k]['name'], **points[k]['stats']}) for k in FILES}
json.dump(dict(meta=meta, links=links), open(f'{OUT}/source/meta.json', 'w'), indent=1)
print(json.dumps(points, indent=1)); print(json.dumps(meta, indent=1))
for k, l in links.items(): print(k, l)
