"""Light's Vigil (C-H7): the live talent with a 50% mana cost decrease (decision of 2 December 2026).
Run: python3 light_vigil_ch7.py

Proposed text: the live text. All ranks cost 50% less mana: 365 / 500 / 670 (live: 730 / 1,000 / 1,340).
  "Applies Light's Vigil to a friendly target for 30 sec. The caster's next Holy Shock on the target incurs no
  cooldown and heals the target and their party for 704 to 744. Only one Vigil per Paladin may be active in each
  party."

Model:
- Live: Light's Vigil rank 3 + Holy Shock, as in healing_b2.py (1.5 sec cast + Holy Shock, 6 sec cooldown, party
  heal 704 + 14.3% of healing power on 5 members, 25% overhealing, Illumination on the Vigil cost).
- ch7(): the same spell with COST x the live mana cost (Illumination returns a % of the lower cost).
- oh: overhealing of the party heal. 25% (the Paladin casts it after party damage). The run also shows 50%.
- buff(): the earlier C-H7 (a stack buff on Holy Shock), withdrawn on 2 December 2026. Kept for the Withdrawn
  ideas values.
"""
import sys
import os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "healing")); sys.path.insert(0, D)
import healing_model as H
from healing_model import Spell, solve
import healing_b2 as B

TS = (180, 300, 600)
X = 0.60   # buff(): party heal, % of the Holy Shock heal
COST = 0.50   # C-H7: part of the live mana cost

def ch7(hp=715, tank=False, cost=None, oh=None, bonus=0.75, rev=0.30, **gear):
    """C-H7: the live Light's Vigil with cost x the live mana cost. oh: overhealing of the party heal (None: 25%)."""
    cost = COST if cost is None else cost
    k = B.paladin_b2(hp, tank, bonus=bonus, rev=rev, lv=True, **gear)
    sp = {s.name: s for s in k["spells"]}; s, hs = sp["Light's Vigil + Holy Shock"], sp["Holy Shock"]
    illum = gear.get("illum") or B.ILLUM
    p_any = 1 - (1 - k["crit"])**5
    s.cost -= (B.LV_COST - cost*1340)*(1 - illum*p_any)   # cost: part of the original 1,340 mana (C-H7: 670)
    if oh is not None:
        party = s.raw - hs.raw
        s.eff = hs.eff + party*(1 - oh)
    return k

def buff(hp=715, tank=False, x=None, icd=6, oh=0.50, bonus=0.75, rev=0.30, **gear):
    x = X if x is None else x
    k = B.paladin_b2(hp, tank, bonus=bonus, rev=rev, lv=False, **gear)
    hs = [s for s in k["spells"] if s.name == "Holy Shock"][0]
    k["spells"] = [s for s in k["spells"] if s.name != "Holy Shock"]
    one = x*hs.raw                                   # party heal on one member: x of the Holy Shock heal (crit included)
    k["spells"].append(Spell("Holy Shock + Light's Vigil", hs.raw + 5*one, hs.eff + 5*one*(1-oh), hs.cost, 1.5,
                             maxn=lambda T, i=icd: T/i + 1, tank=(hs.raw + one)/(hs.raw + 5*one)))
    return k

def live(hp=715, tank=False, bonus=0.75, rev=0.30):
    return B.paladin_b2(hp, tank, bonus=bonus, rev=rev, lv=True)

def vs(f, tank, key):
    out = []
    for T in TS:
        o = B.others(715, T, tank)[key]
        out.append(solve(f(), T, tank)["eff"]/o - 1)
    return " / ".join(f"{v:+.0%}".replace("-", "−") for v in out)

def burst(stacks=3, W=10, melee=True, bonus=0.75, cj=0.06*1512, df=False, hp=715):
    """Healing (raw) and mana in W sec, with full stacks at the start. Judgement has no global cooldown.
    df: Divine Favor (no global cooldown) on the first empowered Holy Shock: a sure critical heal, also on the party heal."""
    k = buff(bonus=bonus); sp = {s.name: s for s in k["spells"]}
    e, f = sp["Holy Shock + Light's Vigil"], sp["Flash of Light"]
    hse, chs, hsp, fol, cfol = e.raw, e.cost, e.raw/(1 + 5*X), f.raw, f.cost
    t, st, icd, hscd, jcd, heal, mana = 0.0, stacks, 0.0, 0.0, 0.0, 0, 0
    while t < W - 1e-9:
        if melee and st == 0 and icd <= t and jcd <= t:
            st += 1; icd = t + 6; jcd = t + 10; mana += cj
        if st > 0:
            st -= 1; mana += chs
            if df: heal += (B.HS_BASE + 1.5/3.5*hp)*1.12*(1 + bonus)*(1 + 5*X); mana += 0.04*1512; df = False
            else: heal += hse
            if icd <= t: st += 1; icd = t + 6
        elif hscd <= t:
            heal += hsp; mana += chs; hscd = t + 10
            if icd <= t: st += 1; icd = t + 6
        else:
            if t + 1.5 > W + 1e-9: break
            heal += fol; mana += cfol
        t += 1.5
    return heal, mana

if __name__ == "__main__":
    for key in ("Druid", "Shaman"):
        print(f"\nAgainst the {key}, 715 healing power, 3 / 5 / 10 min")
        print("| Critical heal | Case | Live | Light's Vigil 50% cost (C-H7) | C-H7 + Reverence 50% (C-H1) |")
        for b, n in ((0.75, "175%"), (1.0, "200%"), (1.25, "225%")):
            for tank in (False, True):
                print(f"| {n} | {'One tank' if tank else 'Raid'} | {vs(lambda: live(tank=tank, bonus=b), tank, key)} | "
                      f"{vs(lambda: ch7(tank=tank, bonus=b), tank, key)} | {vs(lambda: ch7(tank=tank, bonus=b, rev=0.5), tank, key)} |")
    print("\nCost and overhealing, raid with Reverence 50%, against the Druid, 175%")
    for c in (1.0, 0.75, 0.6, 0.5, 0.4):
        print(f"  cost {c:.0%}: oh 25% {vs(lambda: ch7(cost=c, rev=0.5), False, 'Druid')} | oh 50% {vs(lambda: ch7(cost=c, oh=0.5, rev=0.5), False, 'Druid')}")
    print("  earlier buff (withdrawn):", vs(lambda: buff(rev=0.5), False, 'Druid'))
    k = ch7(rev=0.5); s = [s for s in k["spells"] if s.name.startswith("Light's Vigil")][0]
    print(f"\nLight's Vigil + Holy Shock, raid: {s.raw:.0f} raw, {s.cost:.0f} mana (with Illumination), {s.eff/s.cost:.1f} effective healing for each mana point")
    kl = live(rev=0.5); sl = [s for s in kl["spells"] if s.name.startswith("Light's Vigil")][0]
    print(f"Live: {sl.cost:.0f} mana, {sl.eff/sl.cost:.1f} effective healing for each mana point")
    fo = [s for s in k["spells"] if s.name == "Flash of Light"][0]; print(f"Flash of Light: {fo.eff/fo.cost:.1f}")
    for T in TS:
        print(f"Casts in {T//60} min, raid:", {a: round(float(v), 1) for a, v in solve(k, T, False)['casts'].items() if v > 0.05},
              "| live:", {a: round(float(v), 1) for a, v in solve(kl, T, False)['casts'].items() if v > 0.05})
