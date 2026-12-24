# Aggro check: the chance that one of the six damage specs takes the boss from the tank in a 3 min fight.
# A damage dealer takes the boss with more than 110% (melee) or 130% (ranged) of the tank threat, at any time.
# Usage: python3 aggro.py <dps timelines (zzburst)> <tank timelines (FEEDBACK_BURSTDUMP)> ... ; DELAY=<sec> (default 3): the damage dealers start later
import json, os, sys
import numpy as np
THR = {'Fire': 1.3, 'DemonologyFireBrand': 1.3, 'Hunter': 1.3, 'DpsWarrior': 1.1, 'Rogue': 1.1, 'Retribution': 1.1}
N, PAIRS = 360, 10000
rng = np.random.default_rng(3)
shift = int(float(os.environ.get('DELAY', '3')) / 0.5)
arr = lambda x: np.array([r[:N] for r in x])
dps = {s: arr(x) for s, x in json.load(open(sys.argv[1])).items()}
def risk(tank, scale=1.0):
    i = rng.integers(0, len(tank), PAIRS); lost = np.zeros(PAIRS, bool)
    for s, thr in THR.items():
        x = np.zeros((PAIRS, N)); x[:, shift:] = dps[s][rng.integers(0, len(dps[s]), PAIRS)][:, :N - shift]
        lost |= np.any(x > thr * scale * tank[i], axis=1)
    return lost.mean()
for f in sys.argv[2:]:
    tank = arr(json.load(open(f))); avg = tank[:, -1].mean() / 180; lo, hi = 0.2, 3.0
    for _ in range(10):  # the threat per sec that gives a chance of 5%, with the threat curve of this set
        m = (lo + hi) / 2
        if risk(tank, m) > 0.05: lo = m
        else: hi = m
    print(f'{os.path.basename(f)}: {avg:.0f} threat per sec, aggro loss {100 * risk(tank):.1f}%, floor {hi * avg:.0f}', flush=True)
