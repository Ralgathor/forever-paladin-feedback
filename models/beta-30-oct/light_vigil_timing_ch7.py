"""Light's Vigil (C-H7): the value of the party heal with and without the correct moment (27 November 2026).
Run: python3 light_vigil_timing_ch7.py

Monte Carlo, party of 5. A raid hit lands on the whole party. The other healers heal each member in parts of 700.
Party heal: 60% of the Holy Shock heal (985 with critical heals, 715 healing power, 175%) = 591 on each member.
One stack each 6 sec, up to 3. Modes: 'each 6 sec' = cast when a stack comes (the cast plan of the healing model,
51 casts in 5 min). 'after the hit' = keep up to 3 stacks and cast them 0.5 sec after a raid hit, one each 1.5 sec.
The script counts only the party part. The healing model counts it at 50% overhealing:
5 x 591 x 0.5 / 5.9 sec = about 251 effective healing each sec."""
import numpy as np
rng = np.random.default_rng(11)
DT, DUR, N = 0.1, 300.0, 300
def run(mode, h=591.0, A=1500, T=20, R=1.0, F=6.0, chunk=700.0, M=5, icd=6.0, cap=3):
    steps = int(DUR/DT); deficit = np.zeros((N, M)); t_next = T/2*(1+0.2*rng.uniform(-1, 1, N))
    q = [[] for _ in range(N)]; stacks = np.zeros(N); nxt = np.zeros(N); gcd = np.zeros(N); dump = np.full(N, -1.0)
    eff = raw = 0.0
    for i in range(steps):
        t = i*DT
        gain = t >= nxt; stacks[gain] = np.minimum(cap, stacks[gain]+1); nxt[gain] = t+icd
        hit = t >= t_next
        for k in np.nonzero(hit)[0]:
            n = max(1, int(np.ceil(A/chunk))); q[k] += [t+R+j*F/n for j in range(n)]; dump[k] = t+0.5
        deficit[hit] += A; t_next[hit] += T*(1+0.2*rng.uniform(-1, 1, hit.sum()))
        if mode == "each 6 sec": cast = (stacks > 0) & (gcd <= t)
        else: cast = (stacks > 0) & (gcd <= t) & (dump >= 0) & (dump <= t)
        stacks[cast] -= 1; gcd[cast] = t+1.5
        e = np.minimum(h, deficit)*cast[:, None]; raw += h*M*cast.sum(); eff += e.sum(); deficit -= e
        dump[(stacks == 0)] = -1
        for k in range(N):
            while q[k] and q[k][0] <= t:
                q[k].pop(0); deficit[k] = np.maximum(0.0, deficit[k]-chunk)
    return 1-eff/raw, eff/(N*DUR), raw/(N*DUR)
if __name__ == "__main__":
    PAT = [("1,500/20s", dict(A=1500, T=20, F=6)), ("1,000/8s", dict(A=1000, T=8, F=4)), ("2,500/30s", dict(A=2500, T=30, F=8))]
    print("C-H7 party part: overheal %, effective HPS, raw HPS (healing model: about 251 effective, 50% overhealing)")
    for pn, kw in PAT:
        out = [run(m, **kw) for m in ("each 6 sec", "after the hit")]
        print(f"  {pn:10s} each 6 sec: {out[0][0]*100:3.0f}% {out[0][1]:4.0f} eff {out[0][2]:4.0f} raw | after the hit (3 stacks): {out[1][0]*100:3.0f}% {out[1][1]:4.0f} eff {out[1][2]:4.0f} raw")
