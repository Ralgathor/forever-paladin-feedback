"""The pure damage average values: the solo.py output of ec_jobs.json (4 jobs for each spec: base, ench, cons,
both) as {spec: {base, ench, cons, both}}, the format of matched_gear/ec_results.json. The spec and the label of
each value come from its job in ec_jobs.json (solo.py keeps the order of the jobs).
Usage: python3 ec_summary.py <ec_jobs.json> <solo.py output> <ec_results.json>"""
import json, sys

jobs, res = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
if len(jobs) != len(res): sys.exit(f'{len(jobs)} jobs, {len(res)} results')
out = {}
for i, (j, x) in enumerate(zip(jobs, res)):
    if x.get('err'): sys.exit(f"job {i} ({j['spec']} {j['label']}): {x['err']}")
    if x.get('spec', j['spec']) != j['spec']: sys.exit(f"job {i}: spec {x['spec']} in place of {j['spec']}")
    out.setdefault(j['spec'], {})[j['label']] = round(x['dps'], 1)
bad = {s: sorted(v) for s, v in out.items() if sorted(v) != ['base', 'both', 'cons', 'ench']}
if bad: sys.exit(f'missing labels: {bad}')
json.dump(out, open(sys.argv[3], 'w'))
