"""Value of each talent: remove it from the build, the same seeds with and without it.
4 seeds; mean change and its standard error. Run: python3 ablate.py <prot|ret> . Writes logs/ablate_<spec>.json."""
import json, os, statistics as st, sys, math
from concurrent.futures import ThreadPoolExecutor
import bsearch as B
import search as S
SEEDS = [1000003, 2000003, 3000017, 4000037]   # far apart: the iterations must not overlap
BUILDS = {
 "prot": {"live-threat": ("beta", "02-05302102213401531-52233000001"), "live-mid": ("beta", "-05302102313501531-52233000001"),
          "live-surv": ("beta", "-05302102513501531-51233"), "prop-threat": ("prop", "03-3530110213301531-24233001001"),
          "prop-mid": ("prop", "-3530110213501531-53233000001")},
 "ret": {"ret": ("beta", "050050002-503-05233011201301351")}}
CASES = {"prot": ["boss", "surv", "e3"], "ret": ["st", "aoe3"]}
KEYS = {"prot": ["tps", "dtps", "tmi"], "ret": ["dps"]}
IT = int(os.environ.get("IT", "1500"))
def sim(spec, b, mode, case, seed, dur=180, it=None):
    env = {"_TEST": "TestFeedbackRun", "FEEDBACK_DUR": str(dur), "FEEDBACK_ITER": str(it or IT), "FEEDBACK_TALENTS": B.sim_string(b),
           "PROPOSE": B.PROP[spec] if mode == "prop" else "", "FEEDBACK_SEED": str(seed), "GOMAXPROCS": "1"}
    if case in ("fresh", "lean"): env["FEEDBACK_BUFFS"] = {"fresh": "none", "lean": "lean"}[case]  # lean: 5 buffs, all debuffs and consumables
    if spec == "ret":
        env.update(FEEDBACK_ITEMS=S.pool_ids("ret"), FEEDBACK_ENCHANTS=S.pool_enchants("ret"))
        if case.startswith("aoe"): env.update(FEEDBACK_TARGETS=case[3:], FEEDBACK_APL="fb_aoe")
        return B.sim("rettest", "sim/paladin/retribution", env)
    env.update(PROTSETS["surv" if case == "surv" else ""])
    if case.startswith("e"): env["FEEDBACK_TARGETS"] = case[1:]
    return B.sim("prottest", "sim/paladin/protection", env)
PROTSETS = {}
for v in ("", "surv"):
    os.environ["TANK_SET"] = v
    PROTSETS[v] = {"FEEDBACK_ITEMS": S.pool_ids("prot"), "FEEDBACK_ENCHANTS": S.pool_enchants("prot"), "FEEDBACK_CONSUMES": "fullsurv" if v else "full"}
os.environ["TANK_SET"] = ""
def diff(rs, base, k):
    d = [100 * (r[k] / b[k] - 1) for r, b in zip(rs, base)]
    return st.mean(d), st.stdev(d) / math.sqrt(len(d))
if __name__ == "__main__":
    spec = sys.argv[1]; out = {}
    for name, (mode, code) in BUILDS[spec].items():
        b0 = B.decode(code, mode)
        assert B.valid(b0, mode) and sum(b0.values()) == 51, (name, sum(b0.values()))
        var = {"base": b0}
        for k, v in b0.items():
            if v: var["-" + k] = dict(b0, **{k: 0})
        jobs = [(n, c, s) for n in var for c in CASES[spec] for s in SEEDS]
        with ThreadPoolExecutor(4) as ex:
            R = dict(zip(jobs, ex.map(lambda j: sim(spec, var[j[0]], mode, j[1], j[2]), jobs)))
        print(f"## {name} {code}")
        for n in var:
            row = {}
            for c in CASES[spec]:
                for k in KEYS[spec]:
                    if n == "base": row[f"{c}.{k}"] = st.mean(R[n, c, s][k] for s in SEEDS)
                    else: row[f"{c}.{k}"] = diff([R[n, c, s] for s in SEEDS], [R["base", c, s] for s in SEEDS], k)
            out.setdefault(name, {})[n] = row
            pts = b0.get(n[1:], "")
            print(f"{n+str(pts):8s}", " ".join(f"{k}={v:.1f}" if n == "base" else f"{k}={v[0]:+.2f}±{v[1]:.2f}" for k, v in row.items()), flush=True)
        json.dump(out, open(f"{B.LOGD}/ablate_{spec}.json", "w"), indent=1)
