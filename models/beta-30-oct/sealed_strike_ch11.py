"""Sealed Strike (C-H11, new Holy talent, row 5) on the live trees, with C-H1, C-H7 and C-H8.
Run: python3 sealed_strike_ch11.py

Proposed text (rank 2):
  Your Holy Strike can trigger the effect of your active Seal. In addition, while Seal of Light is active your Holy
  Strike heals all party members for an amount equal to 100% of your Intellect, and while Seal of Wisdom is active
  your Holy Strike restores mana equal to 75% of your Intellect.

Game data (wowsims Forever, build 1.60.1.70959): Holy Strike rank 8: 20 mana, 10 sec cooldown, melee range.
Seal of Wisdom rank 3: 200 mana, 30 sec, 15 procs each min, 90 mana. Seal of Light rank 4: 210 mana, 94 healing on
the Paladin. Judgement of Wisdom rank 3: 50% chance, 59 mana for each hit. Judgement does not remove the Seal.

Model:
- Holy Strike: one global cooldown (1.5 sec), 20 mana, no heal of its own, at most one each 10 sec.
- USE: the part of the possible Holy Strikes that the Paladin uses (melee range, the party has damage or the mana
  is low). The Paladin keeps the Seal active only for this part of the fight: one Seal cast (1.5 sec) each 30 sec.
- Seal of Wisdom: each Holy Strike restores WIS x Intellect, + 45 (the Seal effect, 50% chance with a 2.0 speed
  weapon) + 29.5 (Judgement of Wisdom on the target).
- Seal of Light: each Holy Strike heals 5 party members for LIGHT x Intellect each, + 47 on the Paladin.
  Overhealing OH: 25% (the Paladin uses it after party damage). On one tank, the tank receives 1/5.
- Damage Seals and Seal of Justice: no healing value. See the wowsims check in the Holy tab.
"""
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "healing")); sys.path.insert(0, D)
import healing_b2 as B
import holy_power_ch9 as P
from healing_model import Spell, solve

TS = (180, 300, 600)
LIGHT, WIS, OH = 1.00, 0.75, 0.25

def hps(tank, T, seal=None, intel=438, use=0.5, light=LIGHT, wis=WIS, oh=OH, ch9=False, hp=715, oath=0.30):
    k = P.package(tank, P.STEP if ch9 else 0.0, hp=hp, oath=oath)
    if not seal: return solve(k, T, tank)["eff"]
    n = lambda T: use*(T/10 + 1)
    if seal == "wisdom":
        k["spells"].append(Spell("Holy Strike, Seal of Wisdom", 0, 0, 20 - (wis*intel + 45 + 29.5), 1.5, maxn=n)); cost = 200
    else:
        raw = 5*light*intel + 47
        k["spells"].append(Spell("Holy Strike, Seal of Light", raw, raw*(1 - oh), 20, 1.5, maxn=n, tank=0.2 if tank else 0.0)); cost = 210
    Tp = T*(1 - use*1.5/30); k["pool"] -= use*cost*T/30
    return solve(k, Tp, tank)["eff"]*Tp/T

pc = lambda v: f"{v:+.0%}".replace("-", "−")
if __name__ == "__main__":
    for hp, ints in ((715, (300, 438)), (900, (550,))):
        Dr = {(T, t): B.others(hp, T, t)["Druid"] for T in TS for t in (False, True)}
        row = lambda **kw: " | ".join(" / ".join(pc(hps(t, T, hp=hp, **kw)/Dr[(T, t)] - 1) for T in TS) for t in (False, True))
        print(f"\n{hp} healing power, against the Druid, 3 / 5 / 10 min")
        print("| Case | Raid | One tank |\n| --- | --- | --- |")
        print(f"| C-H1 + C-H7 + C-H8 | {row()} |")
        for intel in ints:
            for use in (0.3, 0.5, 1.0):
                for seal in ("light", "wisdom"):
                    print(f"| {intel} Intellect, {use:.0%} of the Holy Strikes, Seal of {seal.title()} | {row(seal=seal, intel=intel, use=use)} |")
        print(f"| C-H9 | {row(ch9=True)} |")
        for seal in ("light", "wisdom"):
            print(f"| C-H9 and C-H11, {ints[-1]} Intellect, 50%, Seal of {seal.title()} | {row(seal=seal, intel=ints[-1], use=0.5, ch9=True)} |")
            print(f"| C-H9 and C-H11, {ints[-1]} Intellect, 100%, Seal of {seal.title()} | {row(seal=seal, intel=ints[-1], use=1.0, ch9=True)} |")
    print("\nOther values, 438 Intellect, 50% of the Holy Strikes, 715 healing power")
    Dr = {(T, t): B.others(715, T, t)["Druid"] for T in TS for t in (False, True)}
    for lab, kw in (("Seal of Light 125%", dict(seal="light", light=1.25)), ("Seal of Light 100%, 50% overhealing", dict(seal="light", oh=0.5)),
                    ("Seal of Wisdom 50%", dict(seal="wisdom", wis=0.5)), ("Seal of Wisdom 100%", dict(seal="wisdom", wis=1.0))):
        print(f"| {lab} | " + " | ".join(" / ".join(pc(hps(t, T, **kw)/Dr[(T, t)] - 1) for T in TS) for t in (False, True)) + " |")
    print("\nAll Holy proposals together (C-H9 and C-H11 with Seal of Wisdom, 50% of the Holy Strikes): options for the one-tank limit")
    for hp, intel in ((715, 438), (900, 550)):
        Dr = {(T, t): B.others(hp, T, t)["Druid"] for T in TS for t in (False, True)}
        for lab, kw in (("as proposed", {}), ("Oath of Light 25%", dict(oath=0.25)), ("Oath of Light 20%", dict(oath=0.20)), ("Seal of Wisdom 50%", dict(wis=0.5)),
                        ("Oath of Light 25%, Seal of Wisdom 50%", dict(oath=0.25, wis=0.5))):
            print(f"| {hp} healing power, {lab} | " + " | ".join(" / ".join(pc(hps(t, T, seal="wisdom", intel=intel, ch9=True, hp=hp, **kw)/Dr[(T, t)] - 1) for T in TS) for t in (False, True)) + " |")
