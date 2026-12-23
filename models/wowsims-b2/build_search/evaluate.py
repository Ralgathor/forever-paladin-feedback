"""Final runs of the chosen builds, 3,000 iterations (Holy: best of 10 rotations). Writes logs/eval_<spec>.json.
Run: python3 evaluate.py <holy|prot|ret> [builds file, default: the group of builds.json]"""
import json, sys, os
from concurrent.futures import ThreadPoolExecutor
import bsearch as B
IT = int(os.environ.get("EVAL_ITER", "3000"))
HOLY_APLS = ["hps", "pace", "eff", "preset", "hps_nolv", "pace_nolv", "eff_hs", "lv_wait", "lv_fol", "lv_hl"]

def holy_case(b, mode, dummies, dur):
    rs = [dict(B.run_holy_one(b, mode, dummies, dur, a, IT), apl=a) for a in HOLY_APLS]
    best = max(rs, key=lambda r: r.get("hps", 0))
    return {"hps": best["hps"], "hpm": best["hpm"], "apl": best["apl"], "oom": best.get("oom"), "spent": best.get("spent"),
            "all": {r["apl"]: [r.get("hps"), r.get("hpm")] for r in rs}}
HOLY_CASES = [(d, t) for d in (1, 9) for t in (60, 300, 600)]
def holy(b, mode):
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda c: holy_case(b, mode, *c), HOLY_CASES))
    return {f"{'tank' if d == 1 else 'raid'}{t}": r for (d, t), r in zip(HOLY_CASES, res)}

PROT_CASES = [("threat", ""), ("surv", ""), ("threat", "3"), ("threat", "5")]
def prot(b, mode):
    def one(c):
        obj, n = c
        return B.run_prot(b, mode, obj + n if obj == "threat" else obj, IT)
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(one, PROT_CASES))
    return dict(zip(["boss_threatset", "boss_survset", "enemies3", "enemies5"], res))

RET_CASES = ["st", "aoe3", "aoe5"]
def ret(b, mode):
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(lambda o: B.run_ret(b, mode, o, IT), RET_CASES))
    return dict(zip(RET_CASES, res))

if __name__ == "__main__":
    spec = sys.argv[1]
    builds = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else json.load(open(os.path.join(B.HERE, "builds.json")))[spec]   # {name: [mode, code]}
    out = {}
    for name, (mode, code) in builds.items():
        b = B.decode(code, mode)
        assert B.valid(b, mode), (name, code)
        out[name] = {"mode": mode, "code": code, "link": B.link(b, mode), "points": sum(b.values()),
                     "res": {"holy": holy, "prot": prot, "ret": ret}[spec](b, mode)}
        print(name, json.dumps(out[name]["res"])[:300], flush=True)
        json.dump(out, open(f"{B.LOGD}/eval_{spec}{os.environ.get('EVAL_TAG', '')}.json", "w"), indent=1)
