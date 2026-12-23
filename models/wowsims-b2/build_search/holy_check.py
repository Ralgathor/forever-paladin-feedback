"""The earlier builds HB1 and HB2 against HB3 and HB4 (the same healing), and Boundless Light with Holy Shock on random
targets. 3,000 iterations. Run: python3 holy_check.py > logs/holy_check.out"""
import json, os
from concurrent.futures import ThreadPoolExecutor
import bsearch as B

NEW = json.load(open(os.path.join(B.HERE, "builds.json")))["holy"]
BUILDS = {"HB1 (live, before)": ("beta", "50325115202121251-5-0503"),
          "HB2 (proposed, before)": ("prop", "50320115202101251-50122000000000002-0503"), **NEW}
CASES = [(1, 60, "pace_nolv"), (1, 600, "eff"), (9, 60, "pace_nolv"), (9, 300, "hps_nolv"), (9, 600, "hps_nolv")]
RANDOM = [(9, 60, "pace_nolv_rnd"), (9, 300, "hps_nolv_rnd"), (9, 600, "hps_nolv_rnd")]

jobs = [(n, B.decode(c, m), m, *case) for n, (m, c) in BUILDS.items() for case in CASES]
b = B.decode(NEW["HB3 (live)"][1], "beta")
jobs += [(f"HB3, Boundless Light {bl}", dict(b, bl=bl), "beta", *case) for bl in (2, 0) for case in RANDOM]
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(lambda j: B.run_holy_one(*j[1:], 3000), jobs))
for j, r in zip(jobs, res):
    print(f"{j[0]:24s} targets={j[3]} dur={j[4]} {j[5]} hps={r['hps']:.1f} hpm={r['hpm']}")
