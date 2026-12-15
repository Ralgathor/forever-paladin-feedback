"""Holy Paladin on the beta of 30 October 2026 (wowsims Forever, branch paladin/hotfix-113554-port, push 113554).
Uses models/healing/healing_model.py of the repo for the Priest, the Druid, the Shaman and the solver.
Run: python3 healing_b2.py

Changes against the beta of 18 October (healing_model.paladin defaults):
- No Blessing of Light. Oath of Light on one ally: Holy Light +400, Flash of Light +115, Holy Shock +229 (only there).
- Holy Power 5/5: no critical chance. Main case (decision of 3 November): the critical heal is 175% (bonus 0.75:
  +50% of the bonus, the rule of Ruin and Elemental Fury). High case: 225% (x1.5 on the full critical heal, bonus 1.25:
  the wowsims reading of aura A_MOD_CRITICAL_HEALING_AMOUNT, an aura that only Holy Power uses; the main case on
  2 November). 200% (+50 points) was the main case from 1 to 2 November.
- Boundless Light 2/2: Holy Shock +30% critical chance on an ally with no Oath of Light. bl_fol: the same for Flash of Light (a withdrawn idea, see Withdrawn ideas).
- Build 38/5/8: Holy (no Divine Strength, no Divine Precision, Purifying Power 1), Divine Intellect 5/5,
  Benediction 5/5, Conviction 3/3 (+6% critical chance, all spells). Reverence 2/2 = 30% (as before).
- Light's Vigil rank 3: no change in cost or heal (only the range, 20 -> 40 yd).
"""
import sys
import os; D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, "..", "healing"))
import healing_model as H
from healing_model import Spell, cd_limit, regen_full, solve, priest, druid, shaman, budget, max_hps, HPG, CRIT_BASE, PAL_CRIT

# Hotfixes of 4 December 2026 (TUNING=dec4): Holy Shock base heal +20% (base value only, not the healing power part),
# Oath of Light +50% (Holy Light +600, Flash of Light +172.5, Holy Shock +343.5). Default: the values before the hotfixes.
# Hotfixes of 15 December 2026 (TUNING=dec15, estimate from the Blizzard post of 12 December; includes dec4):
# Holy Shock base heal x2 (384 -> 768), Oath of Light Flash of Light +350 and Holy Shock +600 (Holy Light +600),
# Illumination 70% (was 50%), Light's Vigil mana cost -20% (1,340 -> 1,072), Infusion of Light: Holy Light 1 sec
# faster for 15 sec after a critical heal (no charges). Oath of Light has no mana cost (the model never counted it).
DEC15 = os.environ.get("TUNING") == "dec15"
DEC4 = os.environ.get("TUNING") == "dec4" or DEC15
HS_BASE = 320 * (1.2 if DEC4 else 1.0) * (2.0 if DEC15 else 1.0)
OATH_HL, OATH_FOL, OATH_HS = (600, 350, 600) if DEC15 else tuple(x * (1.5 if DEC4 else 1.0) for x in (400, 115, 229))
ILLUM = 0.70 if DEC15 else 0.50
LV_COST = 1070 if DEC15 else 1340   # game files of build 71427 (hotfix push 115073): 1,070 (the post: 20% less)
INF15 = DEC15
# Lower ranks (review of 12 December 2026). Forever cuts the healing power coefficient of a low heal rank:
# x clamp((32 + max level - 60) / 20, 0.1, 1) (wowsims EV-0243, Priest logs; Druid Regrowth 5 matches, EV-0274).
# Assumption: the Paladin follows the same rule, and Oath of Light adds its full flat bonus to every rank.
# Rows: (rank, max level, base heal at level 60, base mana cost). Game files (wowsims Forever).
FOL_RANKS = ((1, 25, 51, 35), (2, 31, 72.5, 50), (3, 39, 109, 70), (4, 47, 160.5, 90), (5, 55, 234, 115))
HL_RANKS = ((1, 5, 46, 35), (2, 11, 89, 60), (3, 19, 163.5, 110), (4, 27, 299, 190), (5, 35, 467.5, 275),
            (6, 43, 665, 365), (7, 51, 922, 465), (8, 59, 1243, 580))
HS_RANKS = ((1, 35, 114, 160), (2, 45, 156, 225), (3, 53, 230, 275))   # base before the x1.2 and x2 hotfixes
RANKS = DEC15
def rank_pen(maxlvl):
    return min(max((32 + maxlvl - 60) / 20, 0.1), 1.0)

def paladin_b2(hp=HPG, tank=False, oath=None, bonus=0.75, conv=0.06, boundless=0.30, light=1.12, rev=0.30,
               illum=None, bened=0.10, lv=True, df_cd=120, bl_fol=0.0, spi=336, intel=438, crit=None, ranks=None,
               bond=0.0, bond_oh=0.30):
    """oath: Oath of Light on the healed target (default: True on one tank, False in the raid).
    bonus: critical heal bonus (0.5 = no Holy Power, 1.25 = Holy Power 5/5 with the server rule)."""
    if oath is None: oath = tank
    if illum is None: illum = ILLUM
    if ranks is None: ranks = RANKS
    c = (CRIT_BASE + PAL_CRIT if crit is None else crit) + conv   # crit: critical chance from gear, Intellect and base
    c_hs = c + (0 if oath else boundless)
    o = (lambda v: v) if oath else (lambda v: 0)
    c_fol = c + (0 if oath else bl_fol)   # Boundless Light for Flash of Light (withdrawn idea)
    fol = (308 + o(OATH_FOL) + 1.5/3.5*hp) * light
    hl = (1580 + o(OATH_HL) + 2.5/3.5*hp) * light
    hs = (HS_BASE + o(OATH_HS) + 1.5/3.5*hp) * light
    def direct(h, cc, oh):
        r = h*(1 + bonus*cc)
        return r, r*(1-oh)
    fol_r, fol_e = direct(fol, c_fol, 0.15); hl_r, hl_e = direct(hl, c, 0.20); hs_r, hs_e = direct(hs, c_hs, 0.15)
    fol_cost = 140 - illum*140*c_fol
    hl_cost = 660 - illum*660*c
    hs_cost = 325*(1-bened) - illum*325*c_hs
    p_inf_fol = c_fol                 # Flash of Light critical heal: next Holy Light 1 sec faster
    # 15 December: Infusion of Light lasts 15 sec with no charges. Uptime: a critical heal in the last ~8 casts.
    t_hl = 2.5 - (1 - (1 - c)**8 if INF15 else 0.0)
    t_inf = t_hl if INF15 else 1.5
    sp = []
    df_r = hl*(1 + bonus)
    sp.append(Spell("Divine Favor + Holy Light", df_r, df_r*0.8, 660 - illum*660 + 0.04*1512, t_hl,
                    maxn=cd_limit(df_cd, t_hl)))
    # Holy Shock, then Holy Light on Infusion of Light (chance c_hs). Shown as one spell with the same cooldown.
    sp.append(Spell("Holy Shock", hs_r, hs_e, hs_cost, 1.5, maxn=cd_limit(10, 1.5), groups=(("hs_cd", 1),)))
    if lv:
        # Light's Vigil rank 3 + Holy Shock. The party heal: 704 + 14.3% of healing power, x5. With no Oath on the
        # Vigil target, Boundless Light applies to the Holy Shock (wowsims: the Oath check is on the Holy Shock).
        lvh = 704 + 0.143*hp
        p_any = 1 - (1-c)**5
        one_r, one_e = direct(lvh, c, 0.25)
        lv_cost = LV_COST - illum*LV_COST*p_any + hs_cost
        sp.append(Spell("Light's Vigil + Holy Shock", 5*one_r + hs_r, 5*one_e + hs_e, lv_cost, 3.0,
                        maxn=cd_limit(6, 3.0), tank=(one_r + hs_r)/(5*one_r + hs_r)))
    sp.append(Spell("Flash of Light", fol_r, fol_e, fol_cost, 1.5))
    sp.append(Spell("Flash of Light, Holy Light on Infusion", fol_r + p_inf_fol*hl_r, fol_e + p_inf_fol*hl_e,
                    fol_cost + p_inf_fol*hl_cost, 1.5 + p_inf_fol*t_inf))
    sp.append(Spell("Holy Light", hl_r, hl_e, hl_cost, t_hl))
    k = dict(cls="Paladin", pool=1512 - 280 + 15*intel, regen=regen_full("pal", spi), castfrac=rev,
                extra=None, spells=sp, groups={"hs_cd": cd_limit(10, 1.5)}, crit=c)
    if ranks:
        hs_mult = HS_BASE / 320
        for n, ml, base, cost in FOL_RANKS:
            r, e = direct((base + o(OATH_FOL) + 1.5/3.5*rank_pen(ml)*hp) * light, c_fol, 0.15)
            sp.append(Spell(f"Flash of Light rank {n}", r, e, cost - illum*cost*c_fol, 1.5))
        for n, ml, base, cost in HL_RANKS:
            r, e = direct((base + o(OATH_HL) + 2.5/3.5*rank_pen(ml)*hp) * light, c, 0.20)
            sp.append(Spell(f"Holy Light rank {n}", r, e, cost - illum*cost*c, t_hl))
        for n, ml, base, cost in HS_RANKS:
            r, e = direct((base*hs_mult + o(OATH_HS) + 1.5/3.5*rank_pen(ml)*hp) * light, c_hs, 0.15)
            sp.append(Spell(f"Holy Shock rank {n}", r, e, cost*(1-bened) - illum*cost*c_hs, 1.5,
                            groups=(("hs_cd", 1),)))
    if bond and not oath:
        # Oath of Light (C-H12, proposal of 14 December 2026): each critical heal on a target with no Oath also heals
        # the Oath target for bond x Intellect (no crit, bond_oh overhealing). On one tank, all heals go to the Oath
        # target, thus the effect gives nothing there.
        for s_ in sp:
            n = s_.name
            if n.startswith("Light's Vigil"): crits = 5*c + c_hs
            elif n.startswith("Holy Shock"): crits = c_hs
            elif n.startswith("Divine Favor"): crits = 1.0
            elif n.startswith("Flash of Light, Holy Light on Infusion"): crits = c_fol + p_inf_fol*c
            elif n.startswith("Flash of Light"): crits = c_fol
            else: crits = c
            add = crits * bond * intel
            s_.raw += add; s_.eff += add*(1 - bond_oh)
    return k

def others(hp, T, tank):
    out = {}
    for n, f in (("Priest", priest), ("Druid", druid), ("Shaman", shaman)):
        k = shaman(hp, tank=tank, T=T) if f is shaman else f(hp, tank=tank)
        out[n] = solve(k, T, tank)["eff"]
    return out

TS = (180, 300, 600)
CASES = (("Paladin, beta 18 Oct", lambda hp, tank: H.paladin(hp, tank=tank)),
         ("Paladin, beta 30 Oct", lambda hp, tank: paladin_b2(hp, tank)),
         ("Paladin, beta 30 Oct, crit 175%", lambda hp, tank: paladin_b2(hp, tank, bonus=0.75)),
         ("Paladin, beta 30 Oct, crit 225%", lambda hp, tank: paladin_b2(hp, tank, bonus=1.25)),
         ("Paladin, Boundless Light for Flash of Light +15%, crit 225%", lambda hp, tank: paladin_b2(hp, tank, bonus=1.25, bl_fol=0.15)),
         ("Paladin, Boundless Light for Flash of Light +15%, crit 200%", lambda hp, tank: paladin_b2(hp, tank, bonus=1.0, bl_fol=0.15)),
         ("Paladin, Boundless Light for Flash of Light +15%, crit 175%", lambda hp, tank: paladin_b2(hp, tank, bonus=0.75, bl_fol=0.15)),
         ("Paladin, Flash of Light +30%, crit 200%", lambda hp, tank: paladin_b2(hp, tank, bonus=1.0, bl_fol=0.30)),
         ("Paladin, Flash of Light +30%, crit 225%", lambda hp, tank: paladin_b2(hp, tank, bonus=1.25, bl_fol=0.30)),
         ("Paladin, beta 30 Oct, no Conviction", lambda hp, tank: paladin_b2(hp, tank, conv=0.0)),
         ("Paladin, beta 30 Oct, raid with Oath on all heals (upper limit)", lambda hp, tank: paladin_b2(hp, tank, oath=True)))

if __name__ == "__main__":
    for hp in (715, 900):
        for tank in (False, True):
            print(f"## {'One tank' if tank else 'Raid'}, healing power {hp}: HPS after overhealing, 3 | 5 | 10 min")
            O = {T: others(hp, T, tank) for T in TS}
            for n in ("Priest", "Druid", "Shaman"):
                print(f"  {n:62s} " + " | ".join(f"{O[T][n]:5.0f}" for T in TS))
            for n, f in CASES:
                if tank and "upper" in n: continue
                v = {T: solve(f(hp, tank), T, tank)["eff"] for T in TS}
                print(f"  {n:62s} " + " | ".join(
                    f"{v[T]:5.0f} (Dru {v[T]/O[T]['Druid']-1:+.0%}, Pri {v[T]/O[T]['Priest']-1:+.0%}, "
                    f"Sha {v[T]/O[T]['Shaman']-1:+.0%})" for T in TS))
        print(f"## Maximum raw HPS on one tank, 30 sec, {hp}: Paladin 18 Oct {max_hps(H.paladin(hp)):.0f}, "
              f"30 Oct {max_hps(paladin_b2(hp, True)):.0f}, Druid {max_hps(druid(hp, tank=True)):.0f}, "
              f"Shaman {max_hps(shaman(hp, tank=True, T=30)):.0f}, Priest {max_hps(priest(hp, tank=True)):.0f}")
    for tank in (False, True):
        r = solve(paladin_b2(715, tank), 300, tank)
        print(f"## Cast plan 30 Oct, {'tank' if tank else 'raid'}, 5 min: " +
              ", ".join(f"{a} {b:.0f}" for a, b in r["casts"].items()) + f"; idle {r['idle']:.0f} sec")
