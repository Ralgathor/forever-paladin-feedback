"""The items and enchants that a new wowsims commit adds or changes (28 November 2026).

Usage: python3 delta.py <wowsims clone> <old commit> [new commit, default HEAD]
Writes delta_<new>.txt (item ids, one for each line) and delta_enchants_<new>.txt (enchant effect ids) in this folder,
and prints a summary. The searches take the item file as DELTA=<file> (see README.md).

An item is in the list if:
  - it is new in assets/database/db.json, or a field that the sim uses changed (stats, weapon values, effects,
    proc rate, class, set). A change of the sources, of the atlasloot sources (assets/db_inputs/atlasloot_db.json)
    or of the name counts only if the item pool rule (opt.pre_raid, with the atlasloot file of each commit) changes;
  - its effect is new or removed in the sim (core.HasItemEffect: the effect lists ../tank_gear/effects_<commit>.txt);
  - its id is in a changed line of the item and set code of the sim (sim/common, sim/core/item*, item_sets*.go).
    A proc rate change in the Go code then also opens the item. For a set bonus, the set id or the set name in a
    changed line opens all pieces of the set;
An enchant is in the list if it is new or a field that the sim uses changed (not name, icon, applySpellIds), or its effect id is in a changed line of the
enchant code of the sim (sim/**/*enchant*.go, not the tests).
"""
import json, os, re, subprocess, sys

R = os.path.dirname(os.path.abspath(__file__))
TG = os.path.join(R, '..', 'tank_gear')

def git(W, *a):
    return subprocess.run(['git', '-C', W, *a], capture_output=True, text=True, check=True).stdout

def db_at(W, c):
    return json.loads(git(W, 'show', f'{c}:assets/database/db.json'))

def main():
    W, old = sys.argv[1], sys.argv[2]
    new = sys.argv[3] if len(sys.argv) > 3 else 'HEAD'
    o9, n9 = git(W, 'rev-parse', '--short=9', old).strip(), git(W, 'rev-parse', '--short=9', new).strip()
    A, B = db_at(W, o9), db_at(W, n9)
    ia = {i['id']: i for i in A['items']}; ib = {i['id']: i for i in B['items']}
    added = {i for i in ib if i not in ia}
    sys.path.insert(0, os.path.join(R, '..', 'matched_gear'))
    import opt  # the item pool rule (pre_raid)
    # pre_raid reads the atlasloot sources: use the file of each commit, not the file of the clone
    atl_at = lambda c: {i['id']: i.get('sources', []) for i in json.loads(git(W, 'show', f'{c}:assets/db_inputs/atlasloot_db.json'))['items']}
    def pool(items, c):
        opt.atl = atl_at(c)
        return {i for i, it in items.items() if opt.pre_raid(it)}
    pa, pb = pool(ia, o9), pool(ib, n9)
    IGNORE = {'sources', 'areaTypes', 'name', 'limitCategory'}
    def diff_keys(a, b): return {k for k in set(a) | set(b) if a.get(k) != b.get(k)}
    changed = set()
    for i in ib:
        if i not in ia: continue
        # A change of the sources, the atlasloot sources or the name (PvP titles) counts only if the pool rule changes
        if (i in pa) != (i in pb) or (ia[i] != ib[i] and diff_keys(ia[i], ib[i]) - IGNORE): changed.add(i)
    # effect lists (setup.sh writes the list of each commit)
    eff = lambda c: {int(x) for x in open(os.path.join(TG, f'effects_{c}.txt'))} if os.path.exists(os.path.join(TG, f'effects_{c}.txt')) else None
    ea, eb = eff(o9), eff(n9)
    effect = (ea ^ eb) if ea is not None and eb is not None else set()
    # ids in changed lines of the item code
    paths = ['sim/common', ':(glob)sim/core/item*'] + \
            [p for p in git(W, 'diff', '--name-only', o9, n9).split() if re.search(r'item_sets?|items?_|trinket|enchant', p)]
    diff = git(W, 'diff', '-U0', o9, n9, '--', *paths)
    nums = {int(x) for l in diff.splitlines() if l[:1] in '+-' and not l.startswith(('+++', '---')) for x in re.findall(r'\b(\d{3,6})\b', l)}
    code = nums & set(ib)
    # Set bonus code names the set id or the set name, not the item ids: open all pieces of such a set
    text = '\n'.join(l for l in diff.splitlines() if l[:1] in '+-' and not l.startswith(('+++', '---')))
    for it in ib.values():
        sid, sn = it.get('setId'), it.get('setName')
        if (sid and sid in nums) or (sn and sn in text): code.add(it['id'])
    # only the items that can enter a set: item level 45 or higher, uncommon or better (the pool rule of the searches)
    def can(i):
        it = ib.get(i)
        return it and it['scalingOptions']['0'].get('ilvl', 0) >= 45 and it.get('quality', 0) >= 2
    added, changed, effect, code = ({i for i in x if can(i)} for x in (added, changed, effect, code))
    items = added | changed | effect | code
    # Several enchants share one effect id (one for each item type): compare each (effect id, item id). The UI fields
    # (name, icon, applySpellIds: the spell that puts the enchant on the item) do not change the sim.
    EIGN = {'name', 'icon', 'applySpellIds'}
    ekey = lambda e: (e['effectId'], e.get('itemId', e.get('spellId')))  # since cda92b2e9 (14 December 2026) an enchant keys on effect and spell
    ka = {ekey(e): e for e in A['enchants']}
    eb_ = {e['effectId'] for e in B['enchants']}
    # Enchant ids only from changed lines of the enchant code of the sim (not the tests): the item code has many
    # numbers that are also enchant effect ids
    ep = [p for p in git(W, 'diff', '--name-only', o9, n9, '--', 'sim').split() if 'enchant' in p and not p.endswith('_test.go')]
    ed = git(W, 'diff', '-U0', o9, n9, '--', *ep) if ep else ''
    enums = {int(x) for l in ed.splitlines() if l[:1] in '+-' and not l.startswith(('+++', '---')) for x in re.findall(r'\b(\d{3,6})\b', l)}
    ench = {e['effectId'] for e in B['enchants'] if ekey(e) not in ka
            or diff_keys(ka[ekey(e)], e) - EIGN} | (enums & eb_)
    open(os.path.join(R, f'delta_{n9}.txt'), 'w').write(''.join(f'{i}\n' for i in sorted(items)))
    open(os.path.join(R, f'delta_enchants_{n9}.txt'), 'w').write(''.join(f'{i}\n' for i in sorted(ench)))
    print(f'{o9} -> {n9}: {len(items)} items ({len(added)} new, {len(changed)} changed in the database, '
          f'{len(effect)} with a new or removed sim effect{"" if ea is not None and eb is not None else " (no effect list)"}, '
          f'{len(code)} in changed item code), {len(ench)} enchants')
    print(f'files: round/delta_{n9}.txt, round/delta_enchants_{n9}.txt')

if __name__ == '__main__':
    main()
