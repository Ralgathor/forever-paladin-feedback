"""Talent search for each spec and situation, live and proposed trees (wowsims Forever master fd919354c, 21 December 2026).

Run: python3 bsearch.py <spec> <objective> <tree: beta|prop> <start code> [more start codes]
  ret:  st (one boss), aoe3 (3 enemies, Consecration before Holy Strike), aoe5
  prot: threat, bal, surv (one boss); threat3 (3 enemies)
  holy: tank_sus, raid_sus (mean of 5 and 10 min fights, best of 4 rotations), tank_burst, raid_burst (1 min, best of 3). evaluate.py then uses 10 rotations
A hill climb (1-point moves into talents with value, then one 2-point round), as models/wowsims-b2/search.py.
"""
import json, os, subprocess, sys, statistics
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import search as S   # pool sets and enchants

TREES = json.load(open(os.path.join(HERE, "..", "trees.json")))   # from calculator/index.html (version 6)
W = os.environ.get("WOWSIMS", "/tmp/wowsims-forever")   # both paths: round/setup.sh
BIN = os.environ.get("WOWSIMS_BIN", "/tmp/bin")
LOGD = os.path.join(HERE, "logs"); os.makedirs(LOGD, exist_ok=True)
VALUE = {
    "ret": "ds rev is pp hc dp cg hs di pre ben ij con sanj soc sa ths rep ven cotl uw".split(),
    "prot": "ds is rev hc di red pre sd tb ss sj irf ant hsh rec ic shs tou ben ij con sanj vin soc sa ths ven".split(),
    "holy": "hl rev df ill iol ool hs bl hp lv di con ben cotl".split(),
}
PROP = {"ret": "CR3", "prot": "CP1,NOTOUGH,CR3", "holy": "CH12,CR3"}
NOISE = {"ret": 1.5, "prot": 0.003, "holy": 0.001}
ITER = {"ret": 500, "prot": 1000, "holy": 1000}

def T(mode): return TREES[mode]
def decode(code, mode):
    parts = code.split("-") + ["", "", ""]
    out = {}
    for i, tr in enumerate(("holy", "prot", "ret")):
        keys = [t["key"] for t in T(mode) if t["tree"] == tr]
        for j, k in enumerate(keys):
            out[k] = int(parts[i][j]) if j < len(parts[i]) else 0
    return out
def encode(b, mode):
    return "-".join("".join(str(b[t["key"]]) for t in T(mode) if t["tree"] == tr).rstrip("0")
                    for tr in ("holy", "prot", "ret")).rstrip("-")
def link(b, mode): return ("v6p" if mode == "prop" else "b2") + encode(b, mode)
def sim_string(b):
    bb = {t["key"]: b.get(t["key"], 0) for t in TREES["beta"]}
    return encode(bb, "beta")
def valid(b, mode):
    if sum(b.values()) > 51: return False
    for t in T(mode):
        p = b[t["key"]]
        if p < 0 or p > t["ranks"]: return False
        if p == 0: continue
        below = sum(b[u["key"]] for u in T(mode) if u["tree"] == t["tree"] and u["tier"] < t["tier"])
        if below < (t["tier"] - 1) * 5: return False
        if t["req"] and b[t["req"]] < next(u["ranks"] for u in T(mode) if u["key"] == t["req"]): return False
    return True

def parse(out):
    r = {}
    for line in out.splitlines():
        if line.startswith(("RESULT", "TMI")):
            for kv in line.split()[1:]:
                if "=" in kv:
                    k, v = kv.split("=", 1)
                    try: r[k] = float(v.rstrip("%").split("/")[-1])
                    except ValueError: pass
    if "avg" in r: r["tmi"] = r.pop("avg")
    return r

def sim(binary, d, env):
    e = dict(os.environ, **env)
    return parse(subprocess.run([f"{BIN}/{binary}", "-test.run", env.pop("_TEST"), "-test.v"], cwd=f"{W}/{d}", env=e,
                                capture_output=True, text=True).stdout)

def run_ret(b, mode, obj, it):
    env = {"_TEST": "TestFeedbackRun", "FEEDBACK_DUR": "180", "FEEDBACK_ITER": str(it), "FEEDBACK_TALENTS": sim_string(b),
           "PROPOSE": PROP["ret"] if mode == "prop" else "", "FEEDBACK_ITEMS": S.pool_ids("ret"), "FEEDBACK_ENCHANTS": S.pool_enchants("ret")}
    if obj.startswith("aoe"):
        env.update(FEEDBACK_TARGETS=obj[3:], FEEDBACK_APL="fb_aoe")
    return sim("rettest", "sim/paladin/retribution", env)

def run_prot(b, mode, obj, it):
    surv = obj == "surv"
    os.environ["TANK_SET"] = "surv" if surv else ""
    env = {"_TEST": "TestFeedbackRun", "FEEDBACK_DUR": "180", "FEEDBACK_ITER": str(it), "FEEDBACK_TALENTS": sim_string(b),
           "PROPOSE": PROP["prot"] if mode == "prop" else "", "FEEDBACK_ITEMS": S.pool_ids("prot"), "FEEDBACK_ENCHANTS": S.pool_enchants("prot"),
           "FEEDBACK_CONSUMES": "fullsurv" if surv else "full"}
    if obj.startswith("threat") and obj[6:]:
        env["FEEDBACK_TARGETS"] = obj[6:]
    return sim("prottest", "sim/paladin/protection", env)

HOLY_APL = {"burst": ["hps", "preset", "pace"], "sus": ["pace", "eff", "preset", "hps"]}
def apl_suffix(b):
    """The rotation variant without the spells that the build does not have (see mkapl.py)."""
    s = "_nodf" if b["df"] == 0 else ""
    s += "_nohs" if b["hs"] == 0 else ("_nolvx" if b["lv"] == 0 else "")
    return s + ("_nooath" if b["ool"] == 0 else "")
def run_holy_one(b, mode, dummies, dur, apl, it):
    env = {"_TEST": "TestFeedbackHoly", "FEEDBACK_DUR": str(dur), "FEEDBACK_ITER": str(it), "FEEDBACK_TALENTS": sim_string(b),
           "PROPOSE": PROP["holy"] if mode == "prop" else "", "FEEDBACK_DUMMIES": str(dummies),
           "FEEDBACK_APL": f"{HERE}/apl/{apl}{apl_suffix(b)}.json"}
    return sim("holytest", "sim/paladin/holy", env)
def run_holy(b, mode, obj, it):
    who, kind = obj.split("_")
    dummies = 1 if who == "tank" else 9
    durs = [60] if kind == "burst" else [300, 600]
    r = {}
    for dur in durs:
        apls = [FIXED_APL[dur]] if dur in FIXED_APL else HOLY_APL[kind]
        best = max((dict(run_holy_one(b, mode, dummies, dur, a, it), apl=a) for a in apls), key=lambda x: x.get("hps", 0))
        r[f"hps{dur}"], r[f"hpm{dur}"], r[f"apl{dur}"] = best.get("hps", 0), best.get("hpm", 0), best["apl"]
    r["hps"] = statistics.mean(r[f"hps{d}"] for d in durs)
    return r

FIXED_APL = {}   # the 2-point screen of Holy uses the best rotation of the current build only
RUN = {"ret": run_ret, "prot": run_prot, "holy": run_holy}
def score(spec, obj, r, ref):
    if spec == "ret": return r["dps"]
    if spec == "holy": return r["hps"]
    if obj.startswith("threat"): return r["tps"] / ref["tps"]
    if obj == "surv": return 0.5 * ref["dtps"] / r["dtps"] + 0.5 * ref["tmi"] / r["tmi"]
    return 0.4 * r["tps"] / ref["tps"] + 0.2 * r["dps"] / ref["dps"] + 0.2 * ref["dtps"] / r["dtps"] + 0.2 * ref["tmi"] / r["tmi"]

def moves(b, spec, mode):
    keys = [t["key"] for t in T(mode)]
    for a in keys:
        if b[a] == 0: continue
        for c in VALUE[spec]:
            if c == a or c not in b: continue
            n = dict(b); n[a] -= 1; n[c] += 1
            if valid(n, mode): yield n
    if sum(b.values()) < 51:
        for c in VALUE[spec]:
            if c in b:
                n = dict(b); n[c] += 1
                if valid(n, mode): yield n
def moves2(b, spec, mode):
    keys = [t["key"] for t in T(mode)]
    seen = set()
    for i, a in enumerate(keys):
        for c in keys[i:]:
            if b[a] == 0 or b[c] == 0 or (c == a and b[a] < 2): continue
            for x in VALUE[spec]:
                if x not in b: continue
                for d in (VALUE[spec] if spec != "holy" else keys):   # both points into talents with value (speed)
                    if d not in b: continue
                    n = dict(b); n[a] -= 1; n[c] -= 1; n[x] += 1; n[d] += 1
                    k = encode(n, mode)
                    if n != b and k not in seen and valid(n, mode):
                        seen.add(k); yield n

def batch(spec, obj, mode, cands, it):
    with ThreadPoolExecutor(4) as ex:
        return list(ex.map(lambda n: RUN[spec](n, mode, obj, it), cands))

def fill(b, spec, mode):
    """Fill a build to 51 points: the free points go to the value talents in order."""
    while sum(b.values()) < 51:
        for c in VALUE[spec] + [t["key"] for t in T(mode)]:
            n = dict(b); n[c] = n.get(c, 0) + 1
            if c in b and valid(n, mode): b = n; break
        else: break
    return b

def climb(spec, obj, mode, start, log):
    b = fill(decode(start, mode), spec, mode)
    assert valid(b, mode), start
    it = ITER[spec]
    ref = RUN[spec](b, mode, obj, it); cur = score(spec, obj, ref, ref)
    seen = {encode(b, mode)}; two_done = False
    print(f"start {link(b, mode)} {cur:.4f} {ref}", file=log, flush=True)
    while True:
        cands = [n for n in moves(b, spec, mode) if encode(n, mode) not in seen]
        seen.update(encode(n, mode) for n in cands)
        res = batch(spec, obj, mode, cands, it)
        best = max(zip(cands, res), key=lambda x: score(spec, obj, x[1], ref), default=None)
        if best is None or score(spec, obj, best[1], ref) <= cur + NOISE[spec]:
            if two_done: break
            two_done = True
            c2 = [n for n in moves2(b, spec, mode) if encode(n, mode) not in seen]
            seen.update(encode(n, mode) for n in c2)
            print(f"  2-point round: {len(c2)} moves", file=log, flush=True)
            if spec == "holy":
                cur_r = RUN[spec](b, mode, obj, it)
                FIXED_APL.update({int(k[3:]): v for k, v in cur_r.items() if k.startswith("apl")})
            r2 = batch(spec, obj, mode, c2, 100 if spec == 'ret' else (150 if spec == 'prot' else max(100, it // 4)))
            FIXED_APL.clear()
            top = [n for n, _ in sorted(zip(c2, r2), key=lambda x: -score(spec, obj, x[1], ref))[:6]]
            rr = batch(spec, obj, mode, [b] + top, it * 2)
            base = score(spec, obj, rr[0], ref)
            best = max(zip(top, rr[1:]), key=lambda x: score(spec, obj, x[1], ref), default=None)
            if best is None or score(spec, obj, best[1], ref) <= base + NOISE[spec]: break
        b, cur = best[0], score(spec, obj, best[1], ref)
        print(f"step {link(b, mode)} {cur:.4f} {best[1]} ({len(cands)} moves)", file=log, flush=True)
    return b, ref

if __name__ == "__main__":
    spec, obj, mode = sys.argv[1:4]
    name = f"{spec}-{obj}-{mode}"
    with open(f"{LOGD}/search_{name}.log", "a") as log:
        out = []
        for s in sys.argv[4:]:
            b, ref = climb(spec, obj, mode, s, log)
            out.append(encode(b, mode))
        print("END", " ".join(out), file=log, flush=True)
        json.dump(out, open(f"{LOGD}/final_{name}.json", "w"))
