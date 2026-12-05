"""One driver for the sim runs of a wowsims round (28 November 2026).

Usage: python3 run.py <wowsims clone> [group ...] [--jobs N] [--list] [--dry]
  With no group, all groups run: first the job groups (in parallel, N jobs at a time, default: the number of cores),
  then the command groups (one at a time, each uses all cores).
  Run setup.sh first: it builds the binaries in $WORK/bin (default $HOME/wowsims-work) and writes $WORK/commit.

Each job runs in its own process with the fixed seed of its test. Thus the values are the same as in a run of one job
at a time (run_pool.sh, run_seal_plans.sh, run_seals_tank.sh). The output of each job goes to
$WORK/cache/<commit>/<key>.out. A job with a cache file does not run again: after a stop or a container restart,
start the same command again. The logs in ../logs have the same lines as the logs of the old scripts.

The groups and the tables that use them are in tables.json. check_tables.py lists the tables that are not up to date.
"""
import hashlib, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

R = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(R)  # models/wowsims-b2
WORK = os.environ.get('WORK', os.path.expanduser('~/wowsims-work'))
BIN = os.path.join(WORK, 'bin')

TESTS = {  # tag: (binary, dir, test)
    'P': ('prottest', 'sim/paladin/protection', 'TestFeedbackRun'),
    'W': ('wartest', 'sim/warrior/protection', 'TestFeedbackRun'),
    'D': ('beartest', 'sim/druid/feralbear', 'TestFeedbackBear'),
    'R': ('rettest', 'sim/paladin/retribution', 'TestFeedbackRun'),
    'F': ('wardps', 'sim/warrior/dps', 'TestFeedbackDps'),
}

def ids(path, n=17):
    d = json.load(open(os.path.join(D, path)))
    d = [x.get('id', 0) for x in d['items']] if isinstance(d, dict) else d
    return ','.join(map(str, (d + [0] * n)[:n]))

def ret_enchants():
    e = json.load(open(os.path.join(D, 'matched_gear/enchants_fair.json')))['Retribution']
    return ','.join(str(e.get(str(s), 0)) for s in range(17))

def env_list(s):
    """'A=1 B= C=x' to [('A','1'), ('B',''), ('C','x')], as the shell word split of the old scripts."""
    return [tuple(w.split('=', 1)) for w in s.split() if '=' in w]

def check_jobs(prefix):
    """The job lines of logs/checks_8298ab833.log with these tags (run_pool.sh)."""
    out = []
    for line in open(os.path.join(D, 'logs/checks_8298ab833.log')):
        m = re.match(r'^### (.) \| (.*)$', line.rstrip('\n'))
        if m and m.group(1) in prefix:
            out.append((m.group(1), m.group(2)))
    return out

# ---- job groups ------------------------------------------------------------------------------------------------
# A group gives the log name, the header and its jobs. A job: (title line, tag, fixed env, job env text, grep).

def g_checks(variant):
    """run_pool.sh: '' (tank consumables, R jobs too), 'full' (FEEDBACK_CONSUMES=full), 'surv_full' (survival sets)."""
    surv = variant == 'surv_full'
    V = '_surv' if surv else ''
    CM = {'': '', 'full': 'full', 'surv_full': 'fullsurv'}[variant]
    fixed = {
        'P': [('FEEDBACK_ITEMS', ids(f'tank_gear/set_prot{V}.json')), ('FEEDBACK_ENCHANTS', ids(f'tank_gear/enchants_prot{V}.json')), ('FEEDBACK_CONSUMES', CM)],
        'W': [('FEEDBACK_ITEMS', ids(f'tank_gear/set_war{V}.json')), ('FEEDBACK_ENCHANTS', ids(f'tank_gear/enchants_war{V}.json')), ('FEEDBACK_CONSUMES', CM)],
        'D': [('FEEDBACK_ITEMS', ids(f'tank_gear/set_bear{V}.json')), ('FEEDBACK_ENCHANTS', ids(f'tank_gear/enchants_bear{V}.json')), ('FEEDBACK_CONSUMES', CM)],
        'R': [('FEEDBACK_ITEMS', ids('matched_gear/set_Retribution.json')), ('FEEDBACK_ENCHANTS', ret_enchants()), ('FEEDBACK_CONSUMES', CM)],
    }
    grep = r'RESULT|TMI|PERTARGET|BURST|panic'
    jobs = [(f'### {t} | {e}', t, fixed[t], e, grep) for t, e in check_jobs('PWDR' if variant == '' else 'PWD')]
    e = 'FEEDBACK_DUR=180 PROPOSE=CP1,RD20,NOTOUGH'  # Analysis, Crushing blows, part 3
    jobs.append((f'### P | {e}', 'P', fixed['P'], e, r'RESULT|TMI'))
    suf = {'': '', 'full': '_full', 'surv_full': '_surv_full'}[variant]
    what = {'': 'item pool sets (FEEDBACK_ITEMS), tank consumables for the Paladin',
            'full': 'item pool sets (FEEDBACK_ITEMS), full threat consumables for the three tanks (FEEDBACK_CONSUMES=full)',
            'surv_full': 'item pool sets, surv tank sets (FEEDBACK_ITEMS), full threat consumables for the three tanks (FEEDBACK_CONSUMES=full)'}[variant]
    return {'log': f'checks_{{c}}_pool{suf}.log', 'header': f'# wowsims Forever master {{c}}, {what}. Jobs of checks_8298ab833.log.',
            'jobs': jobs, 'done': True}

def g_warrior_dps():
    jobs = [(f'### {t} | {e}', t, [], e, r'RESULT|panic') for t, e in check_jobs('F')]
    return {'log': 'checks_{c}_warrior_dps.log',
            'header': '# wowsims Forever master {c}: Fury and Arms, wowsims pre-raid set, full buffs (go/feedback_warrior_dps_test.go). Jobs F of checks_8298ab833.log.',
            'jobs': jobs}

def g_seal_plans():
    """run_seal_plans.sh: Seal plans and Seal pairs of Retribution (W29)."""
    fixed = [('FEEDBACK_ITEMS', ids('matched_gear/set_Retribution.json')), ('FEEDBACK_ENCHANTS', ret_enchants())]
    E = []
    for a in 'fb_r1c3 fb_r1c2 fb_r2c2 fb_r1c1 fb_r3c3 fb_r3c1'.split():
        E.append(f'FEEDBACK_APL={a} FEEDBACK_DUR=120 FEEDBACK_BUFFS=full')
    for a in 'fb_r1c3 fb_F1C3 fb_L1C3 fb_W1C3 fb_J1C3 fb_onlyC fb_F1R3 fb_R1F1 fb_R1F3 fb_onlyR fb_W1R3 fb_onlyF'.split():
        E += [f'FEEDBACK_APL={a} FEEDBACK_DUR=120 FEEDBACK_BUFFS=full', f'FEEDBACK_APL={a} FEEDBACK_DUR=300 FEEDBACK_BUFFS=none']
    for a in 'fb_r1c3 fb_F1C3 fb_W1C3'.split():
        E.append(f'FEEDBACK_APL={a} FEEDBACK_DUR=300 FEEDBACK_BUFFS=lean')
    for a in 'fb_r1c3 fb_W1C3'.split():
        E.append(f'FEEDBACK_APL={a} FEEDBACK_DUR=120 FEEDBACK_BUFFS=none')
    return {'log': 'seal_plans_{c}_pool.log',
            'header': '# wowsims Forever master {c}, item pool Retribution set and enchants (enchants_fair.json). APLs of seal_plans_apl.py.',
            'jobs': [(f'### {e}', 'R', fixed, e, r'RESULT|panic') for e in E], 'done': True}

LIVE = '050050002-05302102213301531-502'; SOC = '01005-05302102213301531-50223001'
SEAL_CASES = [(LIVE, 'default'), (LIVE, 'sor'), (SOC, 'default'), (SOC, 'sor'), (SOC, 'soc')]
WPN = [2243, 12794, 871, 13182, 18683, 12797, 6622, 18048, 281586, 276404, 11684]

def g_seals_tank():
    fixed = [('FEEDBACK_ITEMS', ids('tank_gear/set_prot.json')), ('FEEDBACK_ENCHANTS', ids('tank_gear/enchants_prot.json')), ('FEEDBACK_CONSUMES', 'full')]
    jobs = []
    for P in ('', 'C25,CP1'):
        for t, a in SEAL_CASES:
            e = f'FEEDBACK_DUR=180 PROPOSE={P} FEEDBACK_TALENTS={t} FEEDBACK_APL={a}'
            jobs.append((f'### S | {e}', 'P', fixed, e, r'^(TMI|RESULT)'))
    return {'log': 'seals_{c}.log', 'jobs': jobs,
            'header': '# wowsims Forever master {c}, Protection Paladin, item pool threat set (tank_gear/set_prot.json, enchants_prot.json), full threat consumables (FEEDBACK_CONSUMES=full), 3 min, 3,000 iterations. FEEDBACK_APL: default = Seal of Fury, sor = Seal of Righteousness, soc = Seal of Command (apl/sor.apl.siml, apl/soc.apl.siml; copy to ui/specs/paladin/protection/apls/).'}

def g_seals_weapons():
    base = ids('tank_gear/set_prot.json').split(',')
    jobs = []
    for w in WPN:
        it = list(base); it[14] = str(w)
        fixed = [('FEEDBACK_ITEMS', ','.join(it)), ('FEEDBACK_ENCHANTS', ids('tank_gear/enchants_prot.json')), ('FEEDBACK_CONSUMES', 'full')]
        for t, a in SEAL_CASES:
            e = f'WPN={w} FEEDBACK_DUR=180 PROPOSE= FEEDBACK_TALENTS={t} FEEDBACK_APL={a}'
            jobs.append((f'### W | {e}', 'P', fixed, e, r'^(TMI|RESULT)'))
    return {'log': 'seals_weapons_{c}.log', 'jobs': jobs, 'done': True,
            'header': "# Same settings as seals_{c}.log, main hand (slot 14 of FEEDBACK_ITEMS) replaced by WPN, no proposals. WPN: 2243 Hand of Edward the Odd 1.6, 12794 Masterwork Stormhammer 1.6, 871 Flurry Axe 1.5, 13182 Phase Blade 2.1, 18683 Hammer of the Vesper 2.5, 12797 Frostguard 2.8, 6622 Sword of Zeal 2.8, 18048 Mastersmith's Hammer 2.4, 281586 Elderwild Construction Hammer 2.4, 276404 Masterwork Crimson Hammer 2.4, 11684 Ironfoe 2.4."}

GROUPS = {
    'checks': lambda: g_checks(''),
    'checks_full': lambda: g_checks('full'),
    'checks_surv_full': lambda: g_checks('surv_full'),
    'warrior_dps': g_warrior_dps,
    'seal_plans': g_seal_plans,
    'seals_tank': g_seals_tank,
    'seals_weapons': g_seals_weapons,
}

# ---- command groups (finals.py has its own pool of threads, one for each core) --------------------------------------------------
COMMANDS = {
    'finals': ('finals.log', [], 'python3 finals.py',
               '3 min, 3,000 iterations (search.py: FEEDBACK_ITEMS of matched_gear/set_Retribution.json and tank_gear/set_prot.json). Protection: tank consumables (feedbackConsumables). Item pool sets and enchants of the repository.'),
    'finals_full': ('finals_full.log', [('FEEDBACK_CONSUMES', 'full')], 'python3 finals.py prot',
                    'item pool threat set, 3 min, 3,000 iterations. Full threat consumables (FEEDBACK_CONSUMES=full). Protection builds only.'),
    'finals_surv_full': ('finals_surv_full.log', [('TANK_SET', 'surv'), ('FEEDBACK_CONSUMES', 'fullsurv')], 'python3 finals.py prot',
                         'item pool survival set (TANK_SET=surv), 3 min, 3,000 iterations. Full threat consumables with Greater Stoneshield Potion (FEEDBACK_CONSUMES=fullsurv). Protection builds only.'),
    'finals_shock': ('finals_shock.log', [], 'python3 finals.py shock',
                     'item pool Shockadin set (tank_gear/set_shock.json), 3 min, 3,000 iterations.'),
    # Pure damage average (Analysis, Damage, parts 1 and 7): writes matched_gear/ec_results.json, no log.
    # Needs the spec dumps of setup.sh (/tmp/zzdump). Then run models/beta-30-oct/retribution_b2.py.
    'pure_average': (None, [], 'cd matched_gear && python3 enchants_consumables.py && rm -rf /tmp/ms/solo && mkdir -p /tmp/ms/solo && python3 solo.py ec_jobs.json /tmp/ms/ec_out.json'
                     ' && python3 ../round/ec_summary.py ec_jobs.json /tmp/ms/ec_out.json ec_results.json',
                     'pure damage specs, item pool sets, enchants and consumables, 10,000 iterations'),
}

# ---- runner ----------------------------------------------------------------------------------------------------
_bin_hash = {}
def bin_hash(name):
    if name not in _bin_hash:
        h = hashlib.sha1()
        with open(os.path.join(BIN, name), 'rb') as f:
            for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
        _bin_hash[name] = h.hexdigest()[:12]
    return _bin_hash[name]

_ui_hash = {}
def ui_hash(W, cwd):
    """The files of the spec in the clone (APL files, gear sets): a changed or missing APL file gives a new key."""
    d = os.path.join(W, 'ui/specs', os.path.relpath(cwd, 'sim'))
    if d not in _ui_hash:
        h = hashlib.sha1()
        for root, _, files in sorted(os.walk(d)):
            for x in sorted(files):
                h.update(os.path.relpath(os.path.join(root, x), d).encode())
                with open(os.path.join(root, x), 'rb') as f: h.update(f.read())
        _ui_hash[d] = h.hexdigest()[:12]
    return _ui_hash[d]

# The jobs run with this environment only, plus their own settings: a FEEDBACK_* or PROPOSE variable of the shell
# does not change a job, thus the cache key holds all the settings.
BASE_ENV = {k: os.environ[k] for k in ('PATH', 'HOME', 'LANG', 'TMPDIR') if k in os.environ}

def run_job(W, cache, job):
    title, tag, fixed, etext, grep = job
    b, cwd, test = TESTS[tag]
    env = fixed + env_list(etext)
    if os.environ.get('HOTFIX_DEC4'):  # hotfixes of 4 December 2026 (patches/hotfix-dec4.patch)
        env = env + [('HOTFIX_DEC4', os.environ['HOTFIX_DEC4'])]
    key = hashlib.sha1(json.dumps([bin_hash(b), ui_hash(W, cwd), cwd, test, env, grep]).encode()).hexdigest()[:16]
    f = os.path.join(cache, key + '.out')
    if os.path.exists(f):
        return open(f).read(), True
    e = dict(BASE_ENV); e.update(dict(env))
    p = subprocess.run([os.path.join(BIN, b), '-test.run', test, '-test.v'], cwd=os.path.join(W, cwd), env=e,
                       capture_output=True, text=True)
    out = ''.join(l + '\n' for l in (p.stdout + p.stderr).splitlines() if re.search(grep, l))
    # Only a complete result goes to the cache: a job with no line, or a failed job with no panic line (a crash of
    # the binary, a missing file), runs again at the next start. A panic is a result: the C1 jobs panic on each run.
    if out.strip() and (p.returncode == 0 or 'panic' in out):
        with open(f + '.tmp', 'w') as o: o.write(out)
        os.replace(f + '.tmp', f)
    elif p.returncode != 0:
        out += f'ERROR exit code {p.returncode}: ' + (p.stderr.strip().splitlines() or [''])[-1][:200] + '\n'
    return out, False

def main():
    a = sys.argv[1:]
    if not a or a[0].startswith('-'):
        print(__doc__); sys.exit(1)
    W = os.path.abspath(a.pop(0))
    n = os.cpu_count() or 4
    if '--jobs' in a:
        i = a.index('--jobs'); n = int(a[i + 1]); del a[i:i + 2]
    lst, dry = '--list' in a, '--dry' in a
    a = [x for x in a if not x.startswith('--')]
    unknown = [x for x in a if x not in GROUPS and x not in COMMANDS]
    if unknown:
        sys.exit(f'unknown group: {unknown}. Groups: {list(GROUPS) + list(COMMANDS)}')
    c = open(os.path.join(WORK, 'commit')).read().strip()
    head = subprocess.run(['git', '-C', W, 'rev-parse', '--short=9', 'HEAD'], capture_output=True, text=True).stdout.strip()
    if head != c:
        sys.exit(f'the clone is on {head}, the binaries are for {c}: run setup.sh again')
    sel = a or list(GROUPS) + list(COMMANDS)
    groups = {g: GROUPS[g]() for g in sel if g in GROUPS}
    if lst or dry:
        for g, x in groups.items(): print(f'{g}: {len(x["jobs"])} jobs -> logs/{x["log"].format(c=c)}')
        for g in sel:
            if g in COMMANDS: print(f'{g}: {COMMANDS[g][2]} -> {"logs/" + COMMANDS[g][0] if COMMANDS[g][0] else "files"}')
        return
    cache = os.path.join(WORK, 'cache', c); os.makedirs(cache, exist_ok=True)
    flat = [(g, i, j) for g, x in groups.items() for i, j in enumerate(x['jobs'])]
    t0 = time.time(); res = {}; done = [0]; hits = [0]
    def one(item):
        g, i, j = item
        try: out, hit = run_job(W, cache, j)
        except Exception as e: out, hit = f'ERROR exit code: {type(e).__name__}: {e}\n', 0  # the group goes to <log>.failed
        res[(g, i)] = out; done[0] += 1; hits[0] += hit
        if done[0] % 10 == 0 or done[0] == len(flat):
            print(f'  {done[0]}/{len(flat)} jobs ({hits[0]} from the cache), {time.time() - t0:.0f} s', flush=True)
    # The longest groups first, so that the pool stays full at the end
    with ThreadPoolExecutor(n) as ex:
        list(ex.map(one, sorted(flat, key=lambda x: -len(groups[x[0]]['jobs']))))
    for g, x in groups.items():
        bad = sum('panic' in res[(g, i)] for i in range(len(x['jobs'])))
        empty = sum(not res[(g, i)].strip() or 'ERROR exit code' in res[(g, i)] for i in range(len(x['jobs'])))
        # A group with a failed or empty job does not replace the log of the last round: it goes to <log>.failed,
        # with no DONE line, and check_tables.py --mark refuses the group.
        p = os.path.join(D, 'logs', x['log'].format(c=c) + ('.failed' if empty else ''))
        with open(p, 'w') as o:
            o.write(x['header'].format(c=c) + '\n')
            for i, j in enumerate(x['jobs']):
                o.write(j[0] + '\n' + res[(g, i)])
            if x.get('done') and not empty: o.write('DONE\n')
        print(f'{g}: logs/{os.path.basename(p)}' + (f'  WARNING: {bad} jobs panic' if bad else '') + (f'  WARNING: {empty} jobs give no line or fail (not in the cache: start again)' if empty else ''))
    date = subprocess.run(['git', '-C', W, 'log', '-1', '--format=%cs'], capture_output=True, text=True).stdout.strip()
    for g in sel:
        if g not in COMMANDS: continue
        log, env, cmd, what = COMMANDS[g]
        print(f'{g}: {cmd} ...', flush=True); t1 = time.time()
        # The same clean environment as the jobs: a FEEDBACK_*, PROPOSE or TANK_SET variable of the shell does not reach finals.py
        e = dict(BASE_ENV, WOWSIMS=W, RETTEST=os.path.join(BIN, 'rettest'), PROTTEST=os.path.join(BIN, 'prottest'), WORK=WORK); e.update(dict(env))
        out = subprocess.run(cmd, shell=True, cwd=D, env=e, capture_output=True, text=True)
        p = None
        if log:
            # A failed command does not replace the log of the last round: its output goes to <log>.failed
            p = os.path.join(D, 'logs', log + ('' if out.returncode == 0 else '.failed'))
            with open(p, 'w') as o:
                o.write(f'# wowsims Forever master {c} ({date}), {what}\n' + out.stdout)
        print(f'{g}: {"logs/" + os.path.basename(p) if p else "done"}, {time.time() - t1:.0f} s' + (f'  WARNING: {out.stderr.strip()[-300:]}' if out.returncode else ''))
    print(f'all done, {time.time() - t0:.0f} s. Next: python3 {os.path.relpath(os.path.join(R, "check_tables.py"))} {c}')

if __name__ == '__main__':
    main()
