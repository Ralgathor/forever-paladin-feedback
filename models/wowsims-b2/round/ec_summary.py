"""The pure damage average values: the solo.py output of ec_jobs.json (4 jobs for each spec: base, enchants,
consumables, both) as {spec: {base, ench, cons, both}}, the format of matched_gear/ec_results.json.
Usage: python3 ec_summary.py <solo.py output> <ec_results.json>"""
import json, sys

out = {}
for i, x in enumerate(json.load(open(sys.argv[1]))):
    if x.get('err'): sys.exit(f"job {i} ({x['spec']}): {x['err']}")
    out.setdefault(x['spec'], {})[('base', 'ench', 'cons', 'both')[i % 4]] = round(x['dps'], 1)
assert all(len(v) == 4 for v in out.values()), out
json.dump(out, open(sys.argv[2], 'w'))
