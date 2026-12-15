"""Holy Power (C-H9) on the live trees, with Reverence 50% (C-H1), Light's Vigil (C-H7) and Oath of Light 30% (C-H8).
Run: python3 holy_power_ch9.py

Proposed text (rank 5):
  Increases the critical strike healing bonus of your Holy spells by 50%. Each time one of your healing spells does
  not critically strike, the critical strike chance of your next healing spell is increased by 5%. Stacks up to 5
  times. Lasts until one of your healing spells critically strikes.

Model:
- A heal with n stacks has the critical chance c + STEP x n (n = 0 to STACKS). A critical heal removes all stacks.
- avg_crit() gives the average critical chance of this chain. The model adds the difference to the Paladin
  critical chance of all heals.
- The critical heal stays at 175% (Holy Power 5/5, as the live talent).
"""
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "healing")); sys.path.insert(0, D)
import healing_b2 as B, light_vigil_ch7 as L, oath_light_ch8 as O
from healing_model import solve, CRIT_BASE

TS = (180, 300, 600)
STEP, STACKS = 0.05, 5
C0 = B.PAL_CRIT

def avg_crit(c, step=STEP, stacks=STACKS):
    """Average critical chance: stationary state of the stack chain."""
    p = [1.0] + [0.0]*stacks
    for _ in range(2000):
        q = [0.0]*(stacks + 1)
        for n, w in enumerate(p):
            cn = min(1.0, c + step*n)
            q[0] += w*cn; q[min(n + 1, stacks)] += w*(1 - cn)
        p = q
    return sum(w*min(1.0, c + step*n) for n, w in enumerate(p))

def package(tank, step=0.0, stacks=STACKS, hp=715, bonus=0.75, oath=0.30, rev=0.5, cost=None):
    """C-H1 + C-H7 + C-H8, and Holy Power (C-H9) when step > 0.
    rev=0.30 and cost=B.LV_COST/1340: the live Reverence and Light's Vigil (the talent alone on the live version)."""
    c = CRIT_BASE + C0
    B.PAL_CRIT = C0 + (avg_crit(c, step, stacks) - c if step else 0.0)
    B.paladin_b2 = O.oath_pct(oath)
    try: return L.ch7(hp=hp, tank=tank, bonus=bonus, rev=rev, cost=cost)
    finally: B.paladin_b2 = O.ORIG; B.PAL_CRIT = C0

pc = lambda v: f"{v:+.0%}".replace("-", "−")
if __name__ == "__main__":
    c = CRIT_BASE + C0
    print(f"Critical chance of the model: {c:.1%}. With C-H9 5/5: {avg_crit(c):.1%} on average.")
    for hp in (715, 900):
        Dr = {(T, t): B.others(hp, T, t)["Druid"] for T in TS for t in (False, True)}
        print(f"\n{hp} healing power, against the Druid, 3 / 5 / 10 min")
        print("| Case | Raid | One tank |\n| --- | --- | --- |")
        for lab, step, stacks in (("C-H1 + C-H7 + C-H8", 0, 5), ("+ Holy Power 1% for each stack (rank 1)", 0.01, 5), ("+ Holy Power 3% for each stack (rank 3)", 0.03, 5),
                                  ("+ Holy Power 5% for each stack (C-H9, rank 5)", 0.05, 5), ("+ 4% for each stack", 0.04, 5), ("+ 5% for each stack, 3 stacks", 0.05, 3)):
            row = " | ".join(" / ".join(pc(solve(package(t, step, stacks, hp), T, t)["eff"]/Dr[(T, t)] - 1) for T in TS) for t in (False, True))
            print(f"| {lab} | {row} |")
    print("\nAverage critical chance by gear (critical chance without the talent -> with C-H9 5/5)")
    for c in (0.10, 0.15, 0.20, 0.25, 0.30, 0.40):
        print(f"  {c:.0%} -> {avg_crit(c):.1%} (+{avg_crit(c) - c:.1%})")
    print("\nChance of 5 heals in a row with no critical heal")
    for c in (0.10, 0.20, 0.30):
        a = (1 - c)**5; b = 1.0
        for n in range(5): b *= 1 - min(1, c + STEP*n)
        print(f"  {c:.0%}: live {a:.0%}, C-H9 {b:.0%}")
