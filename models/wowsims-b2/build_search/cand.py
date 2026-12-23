"""Candidates against a reference build, 4 seeds that do not overlap, paired. python3 cand.py <spec> <file.json> <dur,..>"""
import json, sys, os, statistics as st
from concurrent.futures import ThreadPoolExecutor
import bsearch as B, ablate as A
A_SEEDS = [1000003, 2000003, 3000017, 4000037]
def main(spec, groups, durs, cases):
    out = {}
    jobs = []
    for g, (mode, codes) in groups.items():
        for n, c in codes.items():
            b = B.decode(c, mode)
            assert B.valid(b, mode) and sum(b.values()) == 51, (g, n, B.valid(b, mode), sum(b.values()))
            for d in durs:
                for cs in cases:
                    for s in A_SEEDS: jobs.append((g, n, d, cs, s, b, mode))
    print(len(jobs), "runs", flush=True)
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda j: A.sim(spec, j[5], j[6], j[3], j[4], dur=j[2]), jobs))
    R = {j[:5]: r for j, r in zip(jobs, res)}
    for g, (mode, codes) in groups.items():
        ref = next(iter(codes)); print("##", g)
        for n, c in codes.items():
            row = []
            for d in durs:
                for cs in cases:
                    rs = [R[g, n, d, cs, s] for s in A_SEEDS]; bs = [R[g, ref, d, cs, s] for s in A_SEEDS]
                    for k in A.KEYS[spec]:
                        m = st.mean(r[k] for r in rs); dd = A.diff(rs, bs, k)
                        out[f"{g}|{n}|{c}|{d}|{cs}|{k}"] = [m, *dd]
                        row.append(f"{d}{cs}.{k}={m:.1f}({dd[0]:+.2f}±{dd[1]:.2f})")
            print(f" {n:12s} {c}\n    ", " ".join(row), flush=True)
    return out
if __name__ == "__main__":
    spec, f = sys.argv[1:3]
    o = main(spec, json.load(open(f)), [int(x) for x in sys.argv[3].split(",")], sys.argv[4].split(","))
    # The name has the fight lengths and cases: a second run with other cases does not replace the first log
    json.dump(o, open(f"{B.LOGD}/cand_{os.path.basename(f)[:-5]}_{sys.argv[3]}_{sys.argv[4]}.json".replace(",", "-"), "w"), indent=1)
