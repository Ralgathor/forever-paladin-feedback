"""Hotfixes of 15 December 2026 ("WoW Forever Class Tuning Incoming - December 15", Blizzard forum post of 12 December
2026). Estimate: wowsims does not have these changes yet (master 775eed4e4, 12 December 2026).
Run: python3 tuning_dec15.py            (Analysis, Healing, part 12)
     python3 tuning_dec15.py --sealed   (the Sealed Strike table of the Holy tab)
     python3 tuning_dec15.py --tables   (the earlier proposal tables with the values of 15 December)

Healing (TUNING=dec15 in healing_b2.py, healing_model.py and recovery_b2.py; includes the hotfixes of 4 December):
- Holy Shock base heal +100%. The model doubles the base of 4 December (384 -> 768). If Blizzard doubles the base
  of before 4 December (320 -> 640), the raid values are about 4 points lower (HS640 below).
- Oath of Light: Holy Shock +600 (was +345), Flash of Light +350 (was +175), Holy Light +600 (no change). No mana cost
  (the model never counted the Oath cost).
- Infusion of Light: no charges. Holy Light is 1 sec faster for the full 15 sec. Uptime in the model: a critical heal
  in the last 8 casts (89% with 23.8% critical chance).
- Illumination: 70% of the base mana cost (was 50%).
- Light's Vigil: all ranks cost 20% less mana (rank 3: 1,340 -> 1,072).
- Shaman: Riptide 8 sec cooldown, 20% of healing power each tick (was 10%), a first tick on application, Chain Heal
  +50% on a Riptide target (was +25%), Purification -0.5 sec on Healing Wave and Chain Heal, Tidal Focus 10% (was 5%),
  Mana Tide Totem +25% (all classes in the model receive Mana Tide).
- Priest: Penance +100%, Soul Warding 60%, Power Infusion on the Priest and on Power Word: Shield. The model Priest
  (the DoubleZug build) has no Penance, no Power Word: Shield and no Power Infusion: no change in the model.
- Druid: no change.
Threat: no Paladin or Druid change. Warrior: the new Enrage (wowsims Protection talents take Enrage 5/5) gives a 30%
chance on each hit taken for +10% Physical damage for 12 sec. Estimate only, see Analysis, Threat.
"""
import os, sys
os.environ["TUNING"] = "dec15"
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "healing")); sys.path.insert(0, D)
import healing_b2 as B
import holy_power_ch9 as P
import sealed_strike_ch11 as S
import recovery_b2 as RB
import recovery as R
from healing_model import solve, max_hps, druid, shaman, priest

TS = (180, 300, 600)
pc = lambda v: f"{v:+.0%}".replace("-", "−")
LIVE = dict(rev=0.30, cost=B.LV_COST/1340)      # the live Reverence and Light's Vigil

def row(f, hp):
    """f(tank, T) -> HPS. Raid | one tank, against the Druid, 3 / 5 / 10 min."""
    return " | ".join(" / ".join(pc(f(t, T)/B.others(hp, T, t)["Druid"] - 1) for T in TS) for t in (False, True))

def pkg(step=0.0, **kw):
    return lambda t, T, hp: solve(P.package(t, step, hp=hp, oath=None, **dict(LIVE, **kw)), T, t)["eff"]

def cases(hp, intel):
    return (("Live (15 December)", pkg()),
            ("Holy Shock base 640 in place of 768", None),
            ("Oath of Light (C-H12), critical heals on others heal the Oath target for 100% of Intellect",
             lambda t, T, hp: solve(B.paladin_b2(hp, t, bond=intel/438), T, t)["eff"]),  # same mana and crit as the live row
            ("Reverence 50% (earlier C-H1)", pkg(rev=0.5)),
            ("Light's Vigil 670 mana (earlier C-H7)", pkg(cost=0.5)),
            ("Holy Power stacks, 5% (earlier C-H9)", pkg(P.STEP)),
            ("Holy Power stacks, 2%", pkg(0.02)),
            ("Sealed Strike (C-H11), Seal of Light, 50% of the Holy Strikes",
             lambda t, T, hp: S.hps(t, T, seal="light", intel=intel, use=0.5, hp=hp, oath=None, **LIVE)),
            ("Sealed Strike (C-H11), Seal of Wisdom, 50% of the Holy Strikes",
             lambda t, T, hp: S.hps(t, T, seal="wisdom", intel=intel, use=0.5, hp=hp, oath=None, **LIVE)),
            ("All five Holy proposals of 4 December", lambda t, T, hp: S.hps(t, T, seal="wisdom", intel=intel, use=0.5,
                                                                              ch9=True, hp=hp, oath=None)))

def hs640(t, T, hp, bonus=0.75):
    old = B.HS_BASE; B.HS_BASE = 640
    try: return solve(P.package(t, 0.0, hp=hp, bonus=bonus, oath=None, **LIVE), T, t)["eff"]
    finally: B.HS_BASE = old

def main():
    for hp, intel in ((715, 438), (900, 550)):
        print(f"\n## {hp} healing power, {intel} Intellect, critical heal 175%: raid | one tank, against the Druid, 3 / 5 / 10 min")
        print("| Case | Raid | One tank |\n| --- | --- | --- |")
        for lab, f in cases(hp, intel):
            f = f or hs640
            print(f"| {lab} | {row(lambda t, T: f(t, T, hp), hp)} |")
    for bonus, lab in ((1.0, "200%"), (1.25, "225%")):
        f = lambda t, T: solve(P.package(t, 0.0, hp=715, bonus=bonus, oath=None, **LIVE), T, t)["eff"]
        print(f"| Live, critical heal {lab}, 715 | {row(f, 715)} |")
        f = lambda t, T: solve(B.paladin_b2(715, t, bonus=bonus, bond=1.0), T, t)["eff"]
        print(f"| Oath of Light (C-H12), critical heal {lab}, 715 | {row(f, 715)} |")
    print("\n## Against the Shaman and the Priest, live, 715, 175%: raid | one tank")
    for key in ("Shaman", "Priest"):
        f = lambda t, T: solve(P.package(t, 0.0, hp=715, oath=None, **LIVE), T, t)["eff"]
        print(f"| {key} | " + " | ".join(" / ".join(pc(f(t, T)/B.others(715, T, t)[key] - 1) for T in TS) for t in (False, True)) + " |")
    print("\n## Oath of Light (C-H12), 715, 175%: against the Shaman and the Priest, raid; sensitivity")
    for key in ("Shaman", "Priest"):
        f = lambda t, T: solve(B.paladin_b2(715, t, bond=1.0), T, t)["eff"]
        print(f"| {key} | " + " / ".join(pc(f(False, T)/B.others(715, T, False)[key] - 1) for T in TS) + " |")
    for lab, kw in (("300 Intellect (fresh level 60)", dict(bond=300/438)), ("50% overhealing on the Oath heal", dict(bond_oh=0.5)),
                    ("50% of Intellect", dict(bond=0.5)), ("150% of Intellect", dict(bond=1.5))):
        f = lambda t, T: solve(B.paladin_b2(715, t, **dict(dict(bond=1.0), **kw)), T, t)["eff"]
        print(f"| {lab} | {row(f, 715)} |")
    print("\n## HPS of the other healers, 715 (raid | one tank, 3 / 5 / 10 min)")
    for key in ("Druid", "Shaman", "Priest"):
        print(f"| {key} | " + " | ".join(" / ".join(f"{B.others(715, T, t)[key]:.0f}" for T in TS) for t in (False, True)) + " |")
    print("\n## Recovery after a large hit, 715, 175%: 3 sec, 6 sec (all cooldowns)")
    dr = [R.best(R.druid_burst(715), W)[0] for W in (3.0, 6.0)]
    for name, case in (("Paladin", RB.paladin_burst_b2(715)), ("Shaman", R.shaman_burst(715)), ("Druid", R.druid_burst(715))):
        v = [R.best(case, W)[0] for W in (3.0, 6.0)]
        print(f"| {name} | {v[0]:.0f} ({pc(v[0]/dr[0] - 1)}) | {v[1]:.0f} ({pc(v[1]/dr[1] - 1)}) |")
    print(f"\nMaximum raw healing each sec on one tank, 30 sec, 715: Paladin {max_hps(B.paladin_b2(715, True)):.0f}, "
          f"Druid {max_hps(druid(715, tank=True)):.0f}, Shaman {max_hps(shaman(715, tank=True, T=30)):.0f}, "
          f"Priest {max_hps(priest(715, tank=True)):.0f}")
    print(f"Oath of Light on the tank, 715 healing power: Holy Light +{B.OATH_HL/(1580 + 2.5/3.5*715):.0%}, "
          f"Flash of Light +{B.OATH_FOL/(308 + 1.5/3.5*715):.0%}, Holy Shock +{B.OATH_HS/(B.HS_BASE + 1.5/3.5*715):.0%}")
    print(f"900 healing power: Holy Light +{B.OATH_HL/(1580 + 2.5/3.5*900):.0%}, "
          f"Flash of Light +{B.OATH_FOL/(308 + 1.5/3.5*900):.0%}, Holy Shock +{B.OATH_HS/(B.HS_BASE + 1.5/3.5*900):.0%}")
    print("\n## One step at a time, 715, 175%: raid | one tank (hotfixes of 4 December, then each change of 15 December)")
    steps = (("4 December", dict(hs=384, oath=(600, 172.5, 343.5), illum=0.5, lv=1340, inf=False)),
             ("+ Holy Shock base x2", dict(hs=768)), ("+ Oath of Light", dict(oath=(600, 350, 600))),
             ("+ Infusion of Light", dict(inf=True)), ("+ Illumination 70%", dict(illum=0.7)), ("+ Light's Vigil -20%", dict(lv=1072)))
    cur = {}; save = (B.HS_BASE, (B.OATH_HL, B.OATH_FOL, B.OATH_HS), B.ILLUM, B.LV_COST, B.INF15)
    for lab, d in steps:
        cur.update(d)
        B.HS_BASE = cur["hs"]; B.OATH_HL, B.OATH_FOL, B.OATH_HS = cur["oath"]; B.ILLUM = cur["illum"]
        B.LV_COST = cur["lv"]; B.INF15 = cur["inf"]
        f = lambda t, T: solve(B.paladin_b2(715, t), T, t)["eff"]
        print(f"| {lab} | {row(f, 715)} |")
    B.HS_BASE, (B.OATH_HL, B.OATH_FOL, B.OATH_HS), B.ILLUM, B.LV_COST, B.INF15 = save

def sealed_table():
    """Sealed Strike (C-H11) on the live version of 15 December: raid | one tank."""
    print("\n## Sealed Strike (C-H11) on the live version, 175%: raid | one tank")
    for hp, intel in ((715, 438), (715, 300), (900, 550)):
        f0 = pkg()
        print(f"| {hp} / {intel} | none | {row(lambda t, T: f0(t, T, hp), hp)} |")
        for use in ((0.3, 0.5, 1.0) if intel == 438 else (0.5,)):
            for seal in ("light", "wisdom"):
                f = lambda t, T: S.hps(t, T, seal=seal, intel=intel, use=use, hp=hp, oath=None, **LIVE)
                print(f"| {hp} / {intel} | {use:.0%} {seal} | {row(f, hp)} |")
    for lab, kw in (("Seal of Light 125%", dict(seal="light", light=1.25)), ("Seal of Light, 50% overhealing", dict(seal="light", oh=0.5)),
                    ("Seal of Wisdom 25%", dict(seal="wisdom", wis=0.25)), ("Seal of Wisdom 75%", dict(seal="wisdom", wis=0.75))):
        f = lambda t, T: S.hps(t, T, use=0.5, oath=None, **dict(LIVE, **kw))
        print(f"| 715 / 438, 50% | {lab} | {row(f, 715)} |")

if __name__ == "__main__" and "--sealed" in sys.argv:
    sealed_table(); sys.exit()
if __name__ == "__main__" and "--tables" in sys.argv:
    import tuning_dec4 as T4
    T4.proposal_tables(); sys.exit()
if __name__ == "__main__":
    main()
