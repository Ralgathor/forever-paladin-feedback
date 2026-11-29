# Retribution

The live version changes most of the Retribution tree. Unsealed Wrath replaces Twist of Light. Conviction now applies to all spells and attacks. Two-Handed Weapon Specialization is now in row 4. In wowsims, Retribution has +3% damage against the beta of 18 October (see Beta test results). The proposal makes Sanctified Judgement useful at each rank.

## Retribution layout

| Row (points necessary) | Talents | Points in the row |
| --- | --- | --- |
| 1 (0) | Deflection, Benediction | 10 |
| 2 (5) | Improved Judgement, Conviction, Sanctified Judgement (C-R3) | 8 |
| 3 (10) | Vindication, Unyielding Faith, Seal of Command, Pursuit of Justice | 8 |
| 4 (15) | Eye for an Eye, Sacred Arbiter, Two-Handed Weapon Specialization | 6 |
| 5 (20) | Turn Evil, Repentance, Vengeance | 6 |
| 6 (25) | Champion of the Light | 5 |
| 7 (30) | Unsealed Wrath | 1 |

- Retribution has 44 points, as in the live version.
- All talents keep their places in the live trees.
- Row 4, column 3 is not free. The arrow from Seal of Command to Vengeance passes through it.

## C-R3. Sanctified Judgement: the return always occurs

- **Problem.** In the live version, each rank increases two values: the chance (33/66/100%) and the return (20/40/60% of the Seal cost). The average return for each Judgement is 7/26/60%. Thus, the first two ranks give almost no mana. The talent has value only at 3/3.
- **Proposed text.** "Your Judgement ability returns 20/40/60% of the Mana cost of the judged seal."
- **Change.** The return occurs on each Judgement at all ranks. Only the % of the Seal cost increases with each rank.
- **Model.** Master of Elements (Mage) returns 10/20/30% of the base mana cost of a spell. Only the % increases with each rank.
- **Total return.** At 3/3, the return does not change: 60% of the base Seal cost. This is 120 mana for Seal of Fury and 126 mana for Seal of Command. Tank and Retribution builds use 3/3. Thus, their mana values do not change.
- **Live.** The live version moves Sanctified Judgement to row 2 (5 points). Its text does not change.

| Rank | Live: average return, Seal of Fury | Sanctified Judgement (C-R3): return, Seal of Fury | Live MPS | Sanctified Judgement (C-R3) MPS |
| --- | --- | --- | --- | --- |
| 1/3 | 13 mana (33% × 20%) | 40 mana | 1.9 | 5.7 |
| 2/3 | 53 mana (66% × 40%) | 80 mana | 7.5 | 11.3 |
| 3/3 | 120 mana | 120 mana | 17.0 | 17.0 |

- **MPS.** Mana per sec with 8.5 Judgements each min: Improved Judgement 2/2 and Swift Judgement.
- **Each point has the same value.** Each rank adds 40 mana for each Judgement. In the live version, rank 1 adds 13 and rank 3 adds 67.
- **Risk.** Row 2 needs only 5 Retribution points. A 6-point dip (Benediction 5, Sanctified Judgement 1) gives 5.7 MPS (live: 1.9). Reverence 2/2 gives 6.1 MPS for 7 Holy points. Thus, the 1-point rank is not too strong.

## Retribution against the pure average

- **Model.** models/beta-30-oct/retribution_b2.py. It uses the wowsims default Retribution build of 1 November (14/6/31) and the wowsims rotation: plan 1 + 3 (see Mana with Unsealed Wrath).
- **Start value.** wowsims Forever master commit dc09e002f0 (27 November 2026, client 1.60.1.71139) gives 939 DPS at fresh level 60. This value uses the item pool Retribution set, the set of the pure average (Analysis, Damage, part 7). With the wowsims default set, it gave 938 on 4 November. Build 70755 adds 5 Vengeance stacks and Holy damage to Two-Handed Weapon Specialization. This gives +3.5% with the default set against 906 DPS on 1 November (Beta test results, W15). The Windfury Totem rule of commit 9f254e8d8 (9 November) gives −10% (939 → 841). Commit 3633d376a does not change this value: Holy Strike and Judgement of Command do not proc Windfury.

  The search of 12 November gives a new set with Warblade of Caer Darrow: +0.8% (841 → 848). Commit 129fcd89e gives Hand of Justice its full proc chance only against Dwarves: −2.1% (848 → 831). The evening search takes Demonshear: +0.9% (831 → 838). The hotfixes of 11 November make the judgements ranged attacks. Thus, they no longer trigger melee weapon procs. The late hotfix of 13 November makes Judgement of Command a melee attack again.

  Judgement of Righteousness and Judgement of Fury stay ranged. With the Two-Handed Weapon Specialization fix of commit 8c7b5a5f5, the value was 831 (825 with all three judgements ranged). Commit 6084403a9 (15 November) makes the Seals proc from the Windfury Totem strike: +6.1% (831 → 882). wowsims now has the ranged judgements itself. The search of 15 November takes Counterattack Lodestone in place of Hand of Justice, with the same value (882). Commit ad6b13af8 (18 November) changes the proc rates of many items: −0.2% with the same set. The search of 18 November takes Destiny: +2.7% (882 → 905). In the evening of 18 November, all specs take enchants with the same rules (no raid source, no Revered or Exalted source, phase 1 only). Retribution takes Superior Strength on the bracers in place of Healing Power: +0.6% (905 → 910). Commit dc09e002f0 (27 November) gives Judgement of Command one weapon proc roll for each hit, not two. With the same set, the value is 915. The search of 28 November takes three pieces of Justice Battlegear (a new crafted Blacksmithing set) and Chained Essence of Eranikus: +2.5% (915 → 939). Master commit a0c26b1758 (29 November) gives the same value. The model gives the increase with gear. The pure average table uses 939. The six item pool sets open in wowsims from the [item pool sets](https://ralgathor.github.io/forever-paladin-feedback/sets/) page. The Seal plan tables below come from commit dc09e002f0 with the item pool set of 28 November and its enchants (939 DPS).
- **Increase with gear.** Retribution damage increases less with gear than Fury damage: ×1.65 against ×1.73 from fresh level 60 to Naxxramas. Fixed base values of the Seals, Judgement and Holy Strike cause this (see Analysis, Damage, part 3).
- **Pure average.** wowsims Forever, with the same pre-raid item pool, enchants and consumables for each spec (Analysis, Damage, part 7). The pure sets come from new searches on master commits 3633d376a (11 November 2026, 464 new items) and 52471a100 (12 November, 69 new items). Five more searches ran. They used 129fcd89e (12 November, evening, Hand of Justice and Ironfoe change), 8c7b5a5f5 (13 November, 46 new items), 6084403a9 (15 November, 98 new items), ad6b13af8 (18 November, new item proc rates) and dc09e002f0 (27 November, crafted class sets). The searches also try all weapons and other items with a proc effect that wowsims implements, for example Ironfoe and Flurry Axe.

  In the item pool run, the pure average is 963 DPS (28 November: 962, 18 November: 935, 9 November: 869), and Retribution 944 (18 November: 920, 9 November: 844). Fury and Combat Rogue use the increase of the model. Hunter, Mage and Warlock increase ×1.75 to Naxxramas (the main case of Analysis, Damage, part 1).

| Build | Fresh level 60 | Pre-raid | Molten Core | Blackwing Lair | Naxxramas |
| --- | --- | --- | --- | --- | --- |
| Live | 98% | 97% | 97% | 95% | 94% |

- **Result.** The live version is at the hybrid target (95%) or above it up to Blackwing Lair. It has 98% at fresh level 60 and 97% in Molten Core. It is at the target in Blackwing Lair (95%), and 1 point below it in Naxxramas (94.3%). From 18 to 27 November, it had 95% in Naxxramas. Before the enchant rules of 18 November (evening), it had 94% in Naxxramas. On 9 November, it was above the target up to Molten Core (97%). The new pure sets of 11 November cause the change: Fury +8.7% with Ironfoe and Flurry Axe, the other pure specs +1.5–3.4%. On 12 November, the pure average and Retribution both increase by 0.3–0.5%.

  On 12 November, evening, the Hand of Justice and Ironfoe change decreases Fury by 5.4%, and the pure average and Retribution both by 1.2–1.3%. Thus, the % do not change. On 13 November, the judgement hotfixes decrease Retribution by 0.6%, and the pure average stays almost the same (−0.1%). Retribution loses half a point. Judgement of Command is melee again (late hotfix of 13 November), thus the loss is less than with all three judgements ranged (−1.5%).

  On 15 November, the Seals proc from the Windfury Totem strike: Retribution +6.0%, Fury +7.6% and the pure average +2.0%. The new sets give the pure average +0.5% more. Retribution gains 3 points (94% → 97% at fresh level 60). On 18 November, Destiny gives Retribution +3.7%, and the pure average gains 2.3% (Combat Rogue +11.3%). Retribution gains 1 point (97% → 98%). On 28 November, the crafted class sets give the Demonology Warlock +10.1%, and Retribution +2.8%. The pure average gains 4.1%. Retribution stays at 98% at fresh level 60, but loses 1 point in Naxxramas (95% → 94%).
- **No damage proposal.** The decision of 9 November keeps the Holy Strike Seal trigger (C1) withdrawn (Withdrawn ideas). With C1, Retribution has 100–103% (Analysis, Damage, part 1).
- **Sacred Arbiter.** Do not decrease it now. At +10%, Retribution loses 0.8% in wowsims (W15).
- **Other cases.** Hunter, Mage and Warlock ×1.60: live 98–100%. ×1.90: live 89–98%.

## Mana with Unsealed Wrath (W29)

- **Rotation.** The wowsims rotation casts Seal of Command after 1 swing with Seal of Righteousness. After 3 swings with Seal of Command, it casts Seal of Righteousness again. The first swing with the new Seal releases the stored copies.
- **Copies of Seal of Command.** Each copy rolls the usual Seal of Command chance. The copies ignore the 1 sec cooldown of the Seal of Command proc (wowsims commit 3989a1237). Thus, 3 copies give 3 chances on one swing.
- **Seal plans.** "1 + 3" is 1 swing with Seal of Righteousness, then 3 swings with Seal of Command. The wowsims rotation is 1 + 3.
- **Cost.** Unsealed Wrath has no Seal cost decrease. Twist of Light had −20%. With fresh level 60 gear, plan 1 + 3 uses 27.8 mana each sec. The income is 14.2 mana each sec (Reverence 2/2 and Blessing of Wisdom). The mana pool (3,029) is empty after 3 min 43 sec.

| Seal plan | wowsims: full buffs, 2 min | Model: damage | Model: mana each sec | Model: mana empty after |
| --- | --- | --- | --- | --- |
| 1 + 3 (wowsims rotation) | 939 DPS | 100% | 27.8 | 3 min 43 sec |
| 1 + 2 | 940 (+0.2%) | 99.2% | 35.6 | 2 min 21 sec |
| 2 + 2 | 918 (−2.2%) | 97.5% | 27.8 | 3 min 43 sec |
| 1 + 1 (a Seal change after each swing) | 926 (−1.3%) | 97.5% | 51.2 | 1 min 21 sec |
| 3 + 3 | 907 (−3.3%) | 97.5% | 19.9 | 8 min 45 sec |
| 3 + 1 | 883 (−6.0%) | 94.9% | 27.8 | 3 min 43 sec |
| Seal of Command only | — | 85.7% | 10.2 | No limit |

- **Model columns.** Fresh level 60, Blessing of Wisdom, no consumables.
- **Result.** Plans 1 + 3 and 1 + 2 give the most damage. The difference (+0.2% for 1 + 2) is in the noise of the sim, and plan 1 + 3 uses less mana (model). A copy of Seal of Command has more value than a copy of Seal of Righteousness. Thus, plan 3 + 1 is the weakest plan with copies.
- **Mana.** At fresh level 60, plan 1 + 3 lasts for a 3 min fight. In a 5 min fight, plan 3 + 3 is the best: −2.5% (model). From Molten Core, plan 1 + 3 is the best in a 5 min fight. The mana costs 2.0% in Molten Core, 0.7% in Blackwing Lair and 0% in Naxxramas. With Reverence 50% (C-H1), plan 1 + 3 lasts 5 min 20 sec at fresh level 60. It is then the best plan at all gear levels.
- **The pure average table above uses plan 1 + 3 and no mana limit.** The start value (939) comes from wowsims with the same plan.
- **Spell data.** Unsealed Wrath has a Seal cost effect at 0% (wowsims spell data, spell 1310735). A −20% value, as Twist of Light had, gives 0% in a 2 min fight and +2.6% in a 5 min fight (model). Plan 1 + 3 then lasts 5 min 40 sec.

**Other Seal pairs (wowsims, plan 1 + 3).** Seal of Command with a second Seal in place of Seal of Righteousness.

| Second Seal | Full buffs, 2 min | No buffs and no consumables, 5 min |
| --- | --- | --- |
| Righteousness | 939 DPS | 316 DPS (mana empty after 1 min 1 sec) |
| Fury | 921 (−1.9%) | 274 (−13%) |
| Light | 883 (−5.9%) | 265 (−16%) |
| Wisdom | 883 (−5.9%) | 345 (+9%, mana empty after 1 min 29 sec) |
| Justice | 884 (−5.8%) | 260 (−18%) |

- **With buffs, Seal of Righteousness is the best second Seal.** Lean buffs, 5 min: Righteousness 710, Fury 696 (−2.0%), Wisdom 675 (−4.9%).
- **Without buffs, Seal of Wisdom is the best second Seal in long fights.** Its copies return mana, thus the Seal changes continue for all of the fight. In a 2 min fight, Wisdom is 6% above Righteousness (353 and 333).

**Plans without Seal of Command (wowsims).** "Fury 1 + Righteousness 3" is 1 swing with Seal of Fury, then 3 swings with Seal of Righteousness.

| Plan | Full buffs, 2 min | No buffs and no consumables, 5 min |
| --- | --- | --- |
| Righteousness 1 + Command 3 (wowsims rotation) | 939 DPS | 316 DPS |
| Command only | 823 (−12%) | 266 (−16%) |
| Fury 1 + Righteousness 3 | 815 (−13%) | 262 (−17%) |
| Wisdom 1 + Righteousness 3 | 782 (−17%) | 319 (+1%) |
| Righteousness only | 746 (−20%) | 252 (−20%) |
| Righteousness 1 + Fury 1 | 659 (−30%) | 228 (−28%) |
| Righteousness 1 + Fury 3 | 655 (−30%) | 220 (−30%) |
| Fury only | 599 (−36%) | 194 (−39%) |

- **Each plan without Seal of Command is 13% or more below the wowsims rotation with buffs.** Seal of Command copies are the main value of Unsealed Wrath.
- **Two Seals give more than one Seal.** Fury 1 + Righteousness 3 is 9% above Righteousness only, because each Fury swing releases 3 Righteousness copies.
- **No Judgement under Seal of Fury.** Since commit dc09e002f0, the wowsims rotation casts no Judgement while Seal of Fury is active, because Judgement of Fury taunts. Thus, the plans with Seal of Fury on 2 or more swings of 4 lose the most (−30% to −36%). Logs: `models/wowsims-b2/logs/seal_plans_dc09e002f_pool.log` (commit dc09e002f0) and `seal_plans_8298ab833_pool.log` (commit 8298ab833, the values until 28 November).

## wowsims check

- **Sim.** wowsims Forever, master commit dc09e002f0 (27 November, client 1.60.1.71139), with the proposals as flags (models/wowsims-b2). Judgement of Righteousness and Judgement of Fury are ranged attacks, and Judgement of Command is a melee attack (wowsims rules). The item pool Retribution set of 28 November, with Destiny, three pieces of Justice Battlegear and Chained Essence of Eranikus. The enchants of 28 November (`matched_gear/enchants_fair.json`). Default rotation, consumables and build (14/6/31), 3,000 iterations (`logs/checks_dc09e002f_pool.log`; the runs of 18 November: `logs/checks_ad6b13af8_pool_ret_enchants.log`). The Seal plans ran on master commit 8298ab833 with the set of 4 November. They use the APLs of `seal_plans_apl.py` (`logs/seal_plans_8298ab833_pool.log`).
- **Full buffs** have Mana Spring Totem, Mana Tide Totem and Atiesh. **Lean buffs** have only Gift of the Wild, Battle Shout, Kings, Might and Wisdom.

| Fight | Live | Seal cost −20% |
| --- | --- | --- |
| 2 min, full buffs | 939 DPS | 0% |
| 5 min, full buffs | 946 DPS | 0% |
| 2 min, lean buffs | 713 DPS | −0.2% |
| 5 min, lean buffs | 710 DPS | +0.9% |

- **Mana.** Only the 5 min run with lean buffs has zero mana, for 6.3 sec. With a 20% Seal cost decrease, it has 0.2 sec. The wowsims consumables now include Major Mana Potion. In the model, plan 1 + 3 has zero mana after 3 min 43 sec, because the model has no consumables.
- **Seal cost −20%.** It has almost no effect in wowsims (−0.2% to +0.9%), because the mana lasts. Only the 5 min run with lean buffs gains (+0.9%). The model gives 0–2.6%.

