"""Check that each sim table of the proposals and builds folders is up to date after a wowsims round (28 November 2026).

tables.json gives the source of each table: a group of run.py ('checks_full', 'seal_plans' ...), a manual sim step
('pure_average', 'levelup', 'links'), 'model' (a Python model with no wowsims run) or 'static' (text only).
A table is found by its file, the first cells of its header row and its number among the tables with the same header.
Each sim table also has "commit": the wowsims commit of its values.

Usage:
  python3 check_tables.py <commit>                 the check (exit code 1 if a problem)
  python3 check_tables.py <commit> --mark <group>  after you update the tables of <group> with the log of <commit>:
                                                   gives these tables the commit. The log of the group must exist.
  python3 check_tables.py --init                   writes tables.json again from the files (keeps sources and commits)

The check gives:
  NEW     a table that is not in tables.json. Give it a source in tables.json.
  OLD     a sim table of a run.py group with an earlier commit. Update it, then --mark its group.
  NO LOG  a sim table whose group has no log for this commit in ../logs.
  MANUAL  a table of a manual step with an earlier commit. It does not count as a problem: these steps do not run
          in each round.
  GONE    an entry of tables.json with no table in the files.
At the end, it lists the sim tables of each group: these are the tables to update after the group runs.
The round of 28 November 2026 missed the Seal plan tables and the tank Seal tables. With this check, they show as OLD.
"""
import glob, json, os, re, sys

R = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(R, '..', '..', '..'))
MANIFEST = os.path.join(R, 'tables.json')
FILES = ['proposals/*.md', 'proposals/analysis/*.md', 'builds/*.md']
SKIP = {'proposals/withdrawn-ideas.md', 'proposals/sources.md'}
MANUAL = {'pure_average', 'levelup', 'links'}

def tables():
    out = []
    for pat in FILES:
        for f in sorted(glob.glob(os.path.join(REPO, pat))):
            rel = os.path.relpath(f, REPO)
            if rel in SKIP: continue
            lines = open(f).read().split('\n')
            heads = [i for i, l in enumerate(lines) if l.startswith('#')]
            seen = {}
            prev = False
            for i, l in enumerate(lines):
                t = l.startswith('|')
                if t and not prev:
                    key = ' | '.join(c.strip() for c in l.strip('|').split('|')[:3])
                    seen[key] = seen.get(key, 0) + 1
                    h0 = max([h for h in heads if h < i], default=0)
                    h1 = min([h for h in heads if h > i], default=len(lines))
                    out.append({'file': rel, 'header': key, 'n': seen[key], 'line': i + 1,
                                'section': lines[h0].strip('# ') if heads and h0 < i else '', 'text': '\n'.join(lines[h0:h1]),
                                'all': '\n'.join(lines)})
                prev = t
    return out

def logs_of(group, c):
    from run import GROUPS, COMMANDS  # the log names of the groups
    if group in GROUPS: return [GROUPS[group]()['log'].format(c=c)]
    if group in COMMANDS and COMMANDS[group][0]: return [COMMANDS[group][0]]
    return []

def main():
    a = sys.argv[1:]
    found = tables()
    old = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else []
    idx = {(e['file'], e['header'], e['n']): e for e in old}
    def save(entries):
        json.dump(entries, open(MANIFEST, 'w'), indent=1, ensure_ascii=False); open(MANIFEST, 'a').write('\n')
    if a and a[0] == '--init':
        new = []
        for t in found:
            e = idx.get((t['file'], t['header'], t['n']), {})
            x = {'file': t['file'], 'header': t['header'], 'n': t['n'], 'section': t['section'], 'source': e.get('source', 'NEW')}
            if e.get('commit'): x['commit'] = e['commit']
            new.append(x)
        save(new); print(f'{len(new)} tables, {sum(e["source"] == "NEW" for e in new)} with no source'); return
    if not a: print(__doc__); sys.exit(1)
    c = a[0][:9]
    sys.path.insert(0, R)
    if len(a) > 2 and a[1] == '--mark':
        g = a[2]
        miss = [l for l in logs_of(g, c) if not os.path.exists(os.path.join(R, '..', 'logs', l))]
        if miss: sys.exit(f'no log {miss} for {c}: run the group first')
        # The finals logs have no commit in their name: the first line of the log must name the commit.
        old_logs = [l for l in logs_of(g, c) if c not in open(os.path.join(R, '..', 'logs', l)).readline()]
        if old_logs: sys.exit(f'the first line of {old_logs} does not name {c}: run the group on this commit first')
        n = 0
        for e in old:
            if g in e['source'].split(','): e['commit'] = c; n += 1
        save(old); print(f'{n} tables of {g} now have commit {c}'); return
    keys = set(); bad = 0; by = {}
    for t in found:
        k = (t['file'], t['header'], t['n']); keys.add(k)
        e = idx.get(k)
        where = f"{t['file']}:{t['line']} [{t['section'][:50]}] | {t['header'][:60]}"
        if not e or e['source'] == 'NEW':
            print('NEW    ', where); bad += 1; continue
        s = e['source']
        if s in ('model', 'static'): continue
        manual = set(s.split(',')) <= MANUAL
        for g in s.split(','):
            by.setdefault(g, []).append(where)
            for log in logs_of(g, c):
                if not os.path.exists(os.path.join(R, '..', 'logs', log)):
                    print('NO LOG ', where, '->', log); bad += 1
        if e.get('commit', '')[:9] != c:
            if manual: print('MANUAL ', where, f"(source {s}, commit {e.get('commit', '?')})")
            else: print('OLD    ', where, f"(source {s}, commit {e.get('commit', '?')})"); bad += 1
    for k in idx:
        if k not in keys: print('GONE   ', k); bad += 1
    print()
    for g in sorted(by):
        print(f'{g}{" (manual step)" if g in MANUAL else ""}: {len(by[g])} tables')
        for w in by[g]: print('   ', w)
    print(f'\n{bad} problems' if bad else '\nall tables up to date')
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
