# Models on the beta of 30 October 2026

These scripts run the models of the Analysis tabs on the live trees (hotfix push 113554, beta of 30 October 2026). The first three use no proposal. They use the repository models with no change. Run each script from any folder, with no argument. Each script also takes the path of its model folder (`../healing`, `../damage` or `..`) as an argument. The healing scripts need numpy and scipy: `pip install -r requirements.txt` in the root folder.

| Script | Run | What it gives |
| --- | --- | --- |
| healing_b2.py | `python3 healing_b2.py` | Holy Paladin against the Priest, the Druid and the Shaman: raid and one tank |
| recovery_b2.py | `python3 recovery_b2.py` | Healing in the first 3 and 6 sec after a large hit on one tank |
| threat_b2.py | `python3 threat_b2.py` | Protection threat and mana against the Warrior and the Druid |
| mana_tables_b2.py | `python3 mana_tables_b2.py` | All Protection tables of Analysis, Mana: income, gear tiers, Consecration, talents, Sanctified Judgement by rank and Lay on Hands |
| threat_tables_b2.py | `python3 threat_tables_b2.py` | All tables of Analysis, Threat: beta and proposed Paladin, gear tiers, flatter gear and groups of enemies |
| holy_proposals_b2.py | `python3 holy_proposals_b2.py` | Reverence 50% (C-H1, proposal since 2 November) and Lingering Light (C-H2, withdrawn) against the Druid: raid and one tank |
| light_vigil_ch7.py | `python3 light_vigil_ch7.py` | Light's Vigil (C-H7): the live spell with a 50% mana cost, raid and one tank against the Druid and the Shaman, with and without Reverence 50% (C-H1), cost and overhealing options. `buff()` keeps the withdrawn design of 3 November |
| tuning_dec4.py | `python3 tuning_dec4.py` (`--tables`: the tables of the Holy tab) | The class tuning of 4 December 2026: Holy against the Druid with the new Oath of Light and Holy Shock values, and the first threat estimate, replaced by the wowsims runs of `../wowsims-b2` (Righteous Fury +80%, −18% Seal of Fury, Judgement of Fury and Holy Shield damage, the new Druid multipliers). Analysis, Threat, part 12 and Analysis, Healing, part 11 |
| tuning_dec15.py | `python3 tuning_dec15.py` (`--sealed`: the Sealed Strike table of the Holy tab, `--tables`: the earlier proposal tables) | The class changes of 15 December 2026 (estimate): Holy against the Druid, the Shaman and the Priest, Oath of Light (C-H12), one change at a time, recovery after a large hit and the maximum healing. Analysis, Healing, part 12 |
| oath_light_ch8.py | `python3 oath_light_ch8.py` | Oath of Light (C-H8, withdrawn on 4 December 2026): 20/25/30/35% in place of the flat values, with C-H1 and C-H7. One tank against the Druid, the Shaman and the Priest, raid, maximum, recovery after a large hit, the Oath bonus by healing power, the HB1 and HB2 values, the talent value, healing for each mana point and the case where Healing Light and Oath of Light add |
| light_vigil_timing_ch7.py | `python3 light_vigil_timing_ch7.py` | Light's Vigil, withdrawn design of 3 November: the party heal when the Paladin casts each 6 sec, and when it keeps the stacks for the moment after a raid hit (Monte Carlo, party of 5) |
| holy_power_ch9.py | `python3 holy_power_ch9.py` | Holy Power (C-H9): the average critical chance with the stacks, raid and one tank against the Druid with C-H1, C-H7 and C-H8, at 715 and 900 healing power |
| sealed_strike_ch11.py | `python3 sealed_strike_ch11.py` | Sealed Strike (C-H11, withdrawn on 14 December 2026), Seal of Wisdom 50% of Intellect: Seal of Light and Seal of Wisdom on 30%, 50% and 100% of the Holy Strikes, by Intellect, with and without C-H9, and the options for the one-tank limit (W31) |
| retribution_b2.py | `python3 retribution_b2.py` | Retribution with Unsealed Wrath: Holy Strike Seal trigger (C1, withdrawn on 2 November 2026), Burning Zeal (C-R4), Seal plans and mana (W29), against the pure average. Start value: wowsims of 1 November (906 DPS), build 14/6/31 |
| damage_tables_b2.py | `python3 damage_tables_b2.py` | Analysis, Damage: stats, sources, increase with gear, % of Fury, the C1 review, Judgement of the Crusader and stat values |
| pvp_burst_b2.py | `python3 pvp_burst_b2.py` | PvP burst in one Hammer of Justice stun, and Reckoning charges in PvP (W6), beta and proposed |
| pool_gear_b2.py | `python3 pool_gear_b2.py` (`--build`: new sets, about 5 min) | Analysis, Healing, part 10: each healer in a set from the level 60 item pool, with the same rules and buffs for all (sets in pool_gear_b2.json) |
| class_gear_b2.py | `python3 class_gear_b2.py` | Analysis, Healing, part 10 (comparison): each healer with the totals of the DoubleZug profiles (November 2026) |
| healing_sens_b2.py | `python3 healing_sens_b2.py` | Analysis, Healing, parts 5, 6 and 9: cost values, Holy Power cases and limits. NOTES_OFF=1 runs it without the development notes of 2 November |
| holy_builds_b2.py | `python3 holy_builds_b2.py` | builds/holy.md: the value of each healing talent and the stat weights of HB1 (model) |
| threat_options_b2.py | `python3 threat_options_b2.py` | Threat options after the development notes of 2 November (not proposals): % of the Warrior at each gear tier |

The talent and spell inputs come from wowsims Forever (branch `paladin/hotfix-113554-port`, 30 October 2026). The wowsims start values (Retribution DPS, Protection TPS) come from master commit `895cd67f9` (1 November 2026, models/wowsims-b2). Each script gives its inputs at the top. The results are in Beta test results and in the Analysis tabs.

**Hotfixes of 4 December 2026.** `healing_b2.py`, `holy_proposals_b2.py`, `recovery_b2.py`, `oath_light_ch8.py` and `light_vigil_ch7.py` read the environment variable `TUNING`. With `TUNING=dec4`, Holy Shock has a base heal of 384 (was 320) and Oath of Light gives +600 / +172.5 / +343.5 (was +400 / +115 / +229). Without it, the scripts give the values before the hotfixes, as in the earlier tables.

**Hotfixes of 15 December 2026.** With `TUNING=dec15`, `healing_b2.py`, `recovery_b2.py`, `../healing/healing_model.py` and `../healing/recovery.py` also use the changes of 15 December: Holy Shock base 768, Oath of Light +600 / +350 / +600, Illumination 70%, Light's Vigil 1,072 mana, Infusion of Light for 15 sec with no charges, the new Shaman values and Mana Tide Totem +25%. `dec15` includes `dec4`. `holy_power_ch9.package()` and `sealed_strike_ch11.hps()` take `rev` and `cost` for the live Reverence and Light's Vigil.

**Lower ranks (review of 12 December 2026).** With `TUNING=dec15`, `paladin_b2` also gives the linear program each lower rank of Flash of Light, Holy Light and Holy Shock (`ranks=False` turns this off). The healing power coefficient of a low rank is ×clamp((32 + maximum level − 60) / 20, 0.1, 1), the Forever rule for heals in wowsims (EV-0243, EV-0274). Oath of Light adds its full flat bonus to each rank (assumption). The ranks share the Holy Shock cooldown. The values of 4 December do not change.
