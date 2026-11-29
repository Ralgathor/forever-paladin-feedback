"""Check that each sim table of the proposals and builds folders is up to date after a wowsims round (28 November 2026).

tables.json gives the source of each table: a group of run.py ('checks_full', 'seal_plans' ...), a manual sim step
('pure_average', 'levelup', 'links'), 'model' (a Python model with no wowsims run) or 'static' (text only).
A table is found by its file, the first cells of its header row and its number among the tables with the same header.
Each sim table also has "commit": the wowsims commit of its values. A table from two groups has "commits", one for
each group, and is up to date only when all its groups have the commit.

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
            seen = {}; seen_s = {}
            prev = False
            for i, l in enumerate(lines):
                t = l.startswith('|')
                if t and not prev:
                    key = ' | '.join(c.strip() for c in l.strip('|').split('|')[:3])
                    seen[key] = seen.get(key, 0) + 1
                    h0 = max([h for h in heads if h < i], default=0)
                    h1 = min([h for h in heads if h > i], default=len(lines))
                    sec = lines[h0].strip('# ') if heads and h0 < i else ''
                    seen_s[(sec, key)] = seen_s.get((sec, key), 0) + 1
                    out.append({'file': rel, 'header': key, 'n': seen[key], 'm': seen_s[(sec, key)], 'line': i + 1,
                                'section': lines[h0].strip('# ') if heads and h0 < i else '', 'text': '\n'.join(lines[h0:h1]),
                                'all': '\n'.join(lines)})
                prev = t
    return out

def logs_of(group, c):
    from run import GROUPS, COMMANDS  # the log names of the groups
    if group in GROUPS: return [GROUPS[group]()['log'].format(c=c)]
    if group in COMMANDS and COMMANDS[group][0]: return [COMMANDS[group][0]]
    return []

def match(found, old):
    """The entry of each table: first by file, section, header and number in the section, then by file, header and
    number in the file. Thus a new table with the same header does not move the entries of the other sections."""
    used, res = set(), {}
    by_s = {}
    for k, e in enumerate(old):
        by_s.setdefault((e['file'], e.get('section', ''), e['header']), []).append(k)
    for j, t in enumerate(found):
        L = by_s.get((t['file'], t['section'], t['header']), [])
        if len(L) >= t['m'] and L[t['m'] - 1] not in used:
            res[j] = L[t['m'] - 1]; used.add(res[j])
    by_n = {(e['file'], e['header'], e['n']): k for k, e in enumerate(old)}
    for j, t in enumerate(found):
        if j not in res:
            k = by_n.get((t['file'], t['header'], t['n']))
            if k is not None and k not in used: res[j] = k; used.add(k)
    return {j: old[k] for j, k in res.items()}, [e for k, e in enumerate(old) if k not in used]

def commit_of(e, g):
    """A table from two groups keeps a commit for each group (commits); a table from one group has commit."""
    return (e.get('commits') or {}).get(g) or e.get('commit', '')

def main():
    a = sys.argv[1:]
    found = tables()
    old = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else []
    hit, gone = match(found, old)
    def save(entries):
        json.dump(entries, open(MANIFEST, 'w'), indent=1, ensure_ascii=False); open(MANIFEST, 'a').write('\n')
    if a and a[0] == '--init':
        new = []
        for j, t in enumerate(found):
            e = hit.get(j, {})
            x = {'file': t['file'], 'header': t['header'], 'n': t['n'], 'section': t['section'], 'source': e.get('source', 'NEW')}
            if e.get('commit'): x['commit'] = e['commit']
            if e.get('commits'): x['commits'] = e['commits']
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
            gs = e['source'].split(',')
            if g in gs:
                if len(gs) > 1: e.setdefault('commits', {})[g] = c
                else: e['commit'] = c
                n += 1
        save(old); print(f'{n} tables of {g} now have commit {c}'); return
    keys = set(); bad = 0; by = {}
    for j, t in enumerate(found):
        e = hit.get(j)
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
        olds = [g for g in s.split(',') if commit_of(e, g)[:9] != c]
        if olds:
            info = f"(source {s}, " + ', '.join(f"{g} {commit_of(e, g) or '?'}" for g in olds) + ')'
            if manual: print('MANUAL ', where, info)
            else: print('OLD    ', where, info); bad += 1
    for e in gone:
        print('GONE   ', e['file'], e.get('section', ''), '|', e['header']); bad += 1
    print()
    for g in sorted(by):
        print(f'{g}{" (manual step)" if g in MANUAL else ""}: {len(by[g])} tables')
        for w in by[g]: print('   ', w)
    print(f'\n{bad} problems' if bad else '\nall tables up to date')
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
