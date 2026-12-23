"""Value of each healing talent: remove it from the build (and the talents that need it), best of 10 rotations."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
import bsearch as B, evaluate as E
E.IT = 1000
BUILDS = {"live": ("beta", "50320215012101251-50012-052300002"), "prop": ("prop", "50320215012101251-50122000000000002-0503")}
DROP = [("hl",), ("rev", "ill"), ("ill",), ("df",), ("iol",), ("ool",), ("hs", "bl", "lv"), ("bl",), ("lv",), ("hp",), ("di",), ("con",), ("ben",)]
CASES = [(1, 60), (1, 300), (1, 600), (9, 60), (9, 300), (9, 600)]
out = {}
for name, (mode, code) in BUILDS.items():
    b0 = B.decode(code, mode)
    jobs = [("base", b0)] + [("-" + "+".join(d), {k: (0 if k in d else v) for k, v in b0.items()}) for d in DROP]
    def ev(j):
        return j[0], {f"{d}_{t}": E.holy_case(j[1], mode, d, t) for d, t in CASES}
    with ThreadPoolExecutor(2) as ex:
        res = dict(ex.map(ev, jobs))
    out[name] = res
    base = res["base"]
    print(name, {k: round(v["hps"], 1) for k, v in base.items()})
    for j, r in res.items():
        if j == "base": continue
        print(f"  {j:14s}", " ".join(f"{k}:{r[k]['hps'] / base[k]['hps'] - 1:+.1%}" for k in base))
json.dump(out, open(B.LOGD + "/holy_values.json", "w"), indent=1)
