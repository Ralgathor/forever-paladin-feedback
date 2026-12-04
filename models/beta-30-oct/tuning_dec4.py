"""Hotfixes of 4 and 7 December 2026 ("Class Tuning Incoming – December 4-7", Blizzard forum post of 4 December 2026).
Run: python3 tuning_dec4.py

Healing (the scripts of this folder with TUNING=dec4, see healing_b2.py):
- Holy Shock base heal +20%. The model applies the +20% to the base value only (320 -> 384), not to the healing power part.
- Oath of Light about +50%: Holy Light +600, Flash of Light +172.5, Holy Shock +343.5 (was +400 / +115 / +229).
Threat (first estimate on the wowsims logs of 29 November, models/wowsims-b2). The wowsims runs with
patches/hotfix-dec4.patch (master f6a0cf831) replace it: see models/wowsims-b2/README.md and Analysis, Threat, part 12.
- Righteous Fury: all threat +80% (was +33%). The +90% for Holy threat does not change.
- Seal of Fury, Judgement of Fury and Holy Shield damage -18%. In wowsims (logs/threat_sources_6084403a9.log),
  these three give 53.4% of the threat of the live tank.
- Druid: Maul threat x1.2 (was x1.75), Lacerate hit x1.5 (was x10/3) with 20% weapon damage per stack (was 10%),
  Lacerate bleed x2.3 (was x10/3), Primal Bite x2.1 (was x3). The Warrior does not change.
"""
import os, sys
os.environ["TUNING"] = "dec4"
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "healing")); sys.path.insert(0, D)
import healing_b2 as B
import light_vigil_ch7 as L
import holy_power_ch9 as P
import sealed_strike_ch11 as S
from healing_model import solve

TS = (180, 300, 600)
pc = lambda v: f"{v:+.0%}".replace("-", "−")

def row(f, hp):
    """f(tank, T) -> HPS. Raid | one tank, against the Druid, 3 / 5 / 10 min."""
    out = []
    for tank in (False, True):
        out.append(" / ".join(pc(f(tank, T)/B.others(hp, T, tank)["Druid"] - 1) for T in TS))
    return " | ".join(out)

def cases(hp, bonus, intel):
    live = lambda t, T: solve(L.live(hp=hp, tank=t, bonus=bonus), T, t)["eff"]
    ch1 = lambda t, T: solve(L.live(hp=hp, tank=t, bonus=bonus, rev=0.5), T, t)["eff"]
    ch17 = lambda t, T: solve(P.package(t, 0.0, hp=hp, bonus=bonus, oath=None), T, t)["eff"]
    ch179 = lambda t, T: solve(P.package(t, P.STEP, hp=hp, bonus=bonus, oath=None), T, t)["eff"]
    def all_(seal):
        def f(t, T):
            if bonus != 0.75: return float("nan")
            return S.hps(t, T, seal=seal, intel=intel, use=0.5, ch9=True, hp=hp, oath=None)
        return f
    return (("Live (4 December)", live), ("Reverence 50% (C-H1)", ch1), ("C-H1 and Light's Vigil (C-H7)", ch17),
            ("C-H1, C-H7 and Holy Power (C-H9)", ch179),
            (f"C-H1, C-H7, C-H9 and Sealed Strike (C-H11), Seal of Wisdom, 50% of the Holy Strikes, {intel} Intellect", all_("wisdom")),
            (f"C-H1, C-H7, C-H9 and Sealed Strike (C-H11), Seal of Light, 50% of the Holy Strikes, {intel} Intellect", all_("light")))

# ------------------------------------------------------------------ threat
# wowsims master a0c26b1758, item pool tank sets of 29 November, full threat consumables, 3 min (logs/checks_a0c26b175_pool_full.log)
WAR, DRUID = 1921.0, 2699.0
PAL = {"live (+33%)": 1453.2, "+80%": 1961.9, "+80% and Redoubt (C-P1)": 2028.1, "+90%": 2070.1, "+90% and Redoubt (C-P1)": 2140.1}
# logs/threat_sources_6084403a9.log: threat of each source over one 3 min fight
PAL_SRC = {"Seal of Fury": 37542.8, "Judgement of Fury": 32445.0, "Holy Shield": 26355.8 + 17133.0}
PAL_TOTAL = 1179.7 * 180
BEAR_SRC = {"Maul": (129931.6, 1.2/1.75), "Lacerate hit": (109130.2, 2*1.5/(10/3)),
            "Lacerate bleed": (62388.8, 2.3/(10/3)), "Primal Bite": (86880.1, 2.1/3)}
BEAR_TOTAL = 2453.8 * 180

def threat():
    share = sum(PAL_SRC.values())/PAL_TOTAL
    k_pal = 1 - 0.18*share
    loss = sum(v*(1 - m) for v, m in BEAR_SRC.values())/BEAR_TOTAL
    druid = DRUID*(1 - loss)
    print(f"Seal of Fury, Judgement of Fury and Holy Shield: {share:.1%} of the Paladin threat. Damage -18%: threat x{k_pal:.3f}")
    print(f"Druid: threat x{1 - loss:.3f} ({DRUID:.0f} -> {druid:.0f}). Warrior: no change ({WAR:.0f}).")
    print("| Case | Threat each sec | % of the Warrior | % of the Druid (4 December) |\n| --- | --- | --- | --- |")
    print(f"| Warrior | {WAR:,.0f} | 100% | {WAR/druid:.0%} |")
    print(f"| Druid | {druid:,.0f} | {druid/WAR:.0%} | 100% |")
    for lab, v in PAL.items():
        k = 1.0 if lab.startswith("live") else k_pal
        t = v*k
        name = "Paladin before 4 December (+33%)" if lab.startswith("live") else f"Paladin, Righteous Fury {lab}"
        print(f"| {name} | {t:,.0f} | {t/WAR:.0%} | {t/druid:.0%} |")

def damage_taken():
    """Seal of Fury absorb 100% of its damage (was 50%) with 18% less damage; Improved Righteous Fury 12% (was 9%).
    wowsims, live tank, 3 min: 282.2 damage taken each sec, Seal of Fury 14,856.7 damage in a 3 min fight (6084403a9)."""
    sof = 14856.7/180
    before = 282.2
    raw = before + 0.5*sof                     # the damage taken each sec before the Seal of Fury absorb
    after = raw*(1 - 0.12)/(1 - 0.09) - 1.0*0.82*sof
    print(f"Damage taken each sec (estimate): {before:.0f} -> {after:.0f} ({after/before - 1:+.0%}). "
          f"Absorb {0.5*sof:.0f} -> {0.82*sof:.0f} each sec.")

def vs_druid(f, hp=715):
    return row(f, hp)

def proposal_tables():
    """The tables of the Holy tab with the values of 4 December (no Oath of Light change: the live flat values x1.5)."""
    hp = 715
    print("\n## Reverence 50% (C-H1), 715 healing power: one tank live | one tank C-H1 | raid live | raid C-H1")
    for bonus, lab in ((0.75, "175%"), (1.0, "200%"), (1.25, "225%")):
        cols = []
        for tank in (True, False):
            for rev in (0.30, 0.50):
                cols.append(" / ".join(pc(solve(L.live(hp=hp, tank=tank, bonus=bonus, rev=rev), T, tank)["eff"]/B.others(hp, T, tank)["Druid"] - 1) for T in TS))
        print(f"| {lab} | " + " | ".join(cols) + " |")
    print("\n## Light's Vigil (C-H7): live | C-H7 | C-H7 and C-H1")
    for bonus, lab in ((0.75, "175%"), (1.0, "200%"), (1.25, "225%")):
        for tank, key in ((False, "Druid"), (False, "Shaman"), (True, "Druid")):
            if bonus != 0.75 and tank: continue
            if bonus == 1.0 and key == "Shaman": continue
            cols = []
            for g in (lambda: L.live(hp=hp, tank=tank, bonus=bonus), lambda: L.ch7(hp=hp, tank=tank, bonus=bonus),
                      lambda: L.ch7(hp=hp, tank=tank, bonus=bonus, rev=0.5)):
                cols.append(" / ".join(pc(solve(g(), T, tank)["eff"]/B.others(hp, T, tank)[key] - 1) for T in TS))
            print(f"| {lab} | {'One tank' if tank else 'Raid'}, against the {key} | " + " | ".join(cols) + " |")
    print("\n## Holy Power (C-H9), with C-H1 and C-H7, 175%: raid | one tank")
    for hp_, steps in ((715, (0.0, 0.01, 0.03, 0.04, 0.05)), (900, (0.0, 0.05))):
        for st in steps:
            f = lambda t, T, st=st, hp_=hp_: solve(P.package(t, st, hp=hp_, oath=None), T, t)["eff"]
            print(f"| {hp_} | {st:.0%} for each stack | {row(f, hp_)} |")
    f = lambda t, T: solve(P.package(t, 0.05, stacks=3, hp=715, oath=None), T, t)["eff"]
    print(f"| 715 | 5%, 3 stacks | {row(f, 715)} |")
    print("\n## Sealed Strike (C-H11), with C-H1 and C-H7, 175%: raid | one tank")
    for hp_, intel in ((715, 438), (715, 300), (900, 550)):
        print(f"| {hp_} / {intel} | none | {row(lambda t, T: S.hps(t, T, intel=intel, hp=hp_, oath=None), hp_)} |")
        for use in (0.3, 0.5, 1.0):
            for seal in ("light", "wisdom"):
                print(f"| {hp_} / {intel} | {use:.0%} {seal} | {row(lambda t, T: S.hps(t, T, seal=seal, intel=intel, use=use, hp=hp_, oath=None), hp_)} |")
    for lab, kw in (("Seal of Light 125%", dict(seal="light", light=1.25)), ("Seal of Light, 50% overhealing", dict(seal="light", oh=0.5)),
                    ("Seal of Wisdom 75%", dict(seal="wisdom", wis=0.75)), ("Seal of Wisdom 100%", dict(seal="wisdom", wis=1.0))):
        print(f"| 715 / 438, 50% | {lab} | {row(lambda t, T: S.hps(t, T, use=0.5, oath=None, **kw), 715)} |")
    print("\n## All Holy proposals (C-H1, C-H7, C-H9, C-H11 with Seal of Wisdom on 50%), 175%: raid | one tank")
    for hp_, intel in ((715, 438), (900, 550)):
        for lab, kw in (("as proposed", {}), ("Seal of Wisdom 75%", dict(wis=0.75)), ("Seal of Light", dict(seal="light"))):
            kw = dict(dict(seal="wisdom"), **kw)
            print(f"| {hp_} and {intel} | {lab} | {row(lambda t, T: S.hps(t, T, intel=intel, use=0.5, ch9=True, hp=hp_, oath=None, **kw), hp_)} |")

if __name__ == "__main__" and "--tables" in sys.argv:
    proposal_tables(); sys.exit()

if __name__ == "__main__":
    print("## Healing against the Druid, raid | one tank, 3 / 5 / 10 min")
    for hp, intel in ((715, 438), (900, 550)):
        for bonus, crit in ((0.75, "175%"), (1.25, "225%")):
            print(f"\n{hp} healing power, critical heal {crit}")
            print("| Case | Raid | One tank |\n| --- | --- | --- |")
            for lab, f in cases(hp, bonus, intel):
                if bonus != 0.75 and "C-H11" in lab: continue
                print(f"| {lab} | {row(f, hp)} |")
    print(f"\nOath of Light on the tank, 715 healing power: Holy Light +{B.OATH_HL/(1580 + 2.5/3.5*715):.0%}, "
          f"Flash of Light +{B.OATH_FOL/(308 + 1.5/3.5*715):.0%}, Holy Shock +{B.OATH_HS/(B.HS_BASE + 1.5/3.5*715):.0%}")
    print(f"900 healing power: Holy Light +{B.OATH_HL/(1580 + 2.5/3.5*900):.0%}, "
          f"Flash of Light +{B.OATH_FOL/(308 + 1.5/3.5*900):.0%}, Holy Shock +{B.OATH_HS/(B.HS_BASE + 1.5/3.5*900):.0%}")
    print("\n## Threat (first estimate, replaced by the wowsims runs with patches/hotfix-dec4.patch)")
    threat()
    damage_taken()
