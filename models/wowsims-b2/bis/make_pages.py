# Writes the pages sets/preraid-*.html and sets/raid-*.html from the links of bis/<pool>/ (10 December 2026).
# Usage: python3 make_pages.py (from any folder)
import json, os
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, '..', '..', '..', 'sets')
DPS = {'DpsWarrior': ('fury-warrior', 'Fury Warrior'), 'Rogue': ('combat-rogue', 'Combat Rogue'), 'Hunter': ('hunter', 'Hunter'),
       'Fire': ('fire-mage', 'Fire Mage'), 'DemonologyFireBrand': ('demonology-warlock', 'Demonology Warlock'),
       'Retribution': ('retribution', 'Retribution')}
TANK = {'prot': ('tank-protection-paladin', 'Protection Paladin threat'), 'war': ('tank-protection-warrior', 'Protection Warrior threat'),
        'bear': ('tank-bear-druid', 'Bear Druid threat'), 'prot_surv': ('tank-surv-protection-paladin', 'Protection Paladin survival'),
        'war_surv': ('tank-surv-protection-warrior', 'Protection Warrior survival'), 'bear_surv': ('tank-surv-bear-druid', 'Bear Druid survival'),
        'shock': ('build-shockadin', 'Shockadin')}
LABEL = {'preraid': 'pre-raid BiS set', 'raid': 'raid BiS set'}
def page(slug, title, url):
    return (f'<!doctype html>\n<meta charset="utf-8">\n<title>{title}</title>\n'
            f'<meta http-equiv="refresh" content="0; url={url}">\n'
            f'<p>Opening the {title} in wowsims. If the page does not open, <a href="{url}">select this link</a>.</p>\n')
for pool in ('preraid', 'raid'):
    d = os.path.join(H, pool)
    if not os.path.exists(os.path.join(d, 'dps_links.json')): continue
    for spec, enc in json.load(open(os.path.join(d, 'dps_links.json'))).items():
        slug, name = DPS[spec]; path = {'DpsWarrior': 'warrior/dps', 'Rogue': 'rogue/dps', 'Hunter': 'hunter/dps', 'Fire': 'mage/dps',
                                       'DemonologyFireBrand': 'warlock/dps', 'Retribution': 'paladin/retribution'}[spec]
        open(os.path.join(OUT, f'{pool}-{slug}.html'), 'w').write(page(slug, f'{name} {LABEL[pool]}', f'https://www.wowsims.com/forever/{path}/#{enc}'))
    for j in json.load(open(os.path.join(d, 'tank_links.json'))):
        slug, name = TANK[j['name']]
        open(os.path.join(OUT, f'{pool}-{slug}.html'), 'w').write(page(slug, f'{name} {LABEL[pool]}', j['url']))
    print(pool, 'done')
