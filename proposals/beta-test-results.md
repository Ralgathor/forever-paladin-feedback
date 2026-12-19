# Beta test results

## Class changes of 15 December 2026

Blizzard published two posts with class changes on 12 December 2026 ([Blizzard forums](https://us.forums.blizzard.com/en/wow/t/wow-forever-class-tuning-incoming-december-15/2447984)). The changes went live on 15 December 2026 with hotfix push 115073 (client build 1.60.1.71427). The first post improves the healing of three classes "who have fallen behind in group content at max level": Paladin, Priest and Shaman. The second post changes the Warrior, "especially in PvP situations". wowsims master `484de468f` (15 December) reads the new game files: they have all the values of the post. The healing values come from the model (`models/beta-30-oct/tuning_dec15.py`). The threat values come from wowsims.

| Change | Before | Result |
| --- | --- | --- |
| Holy: Holy Shock base healing +100% | 384 (rank 4) | 768 in the game files: the base of 4 December ×2, as in the model |
| Holy: Oath of Light Holy Shock +600, Flash of Light +350, no mana cost | +345, +175, a mana cost | At 715 healing power: Holy Light +29%, Flash of Light +57%, Holy Shock +56% on the Oath target |
| Holy: Infusion of Light has no charges. Holy Light is 1 sec faster for the full 15 sec | One faster Holy Light | Small effect in the model: the Paladin casts Flash of Light on one tank |
| Holy: Illumination returns 70% of the base mana cost | 50% | The raid healing increases by about 15 points (the raid case is limited by mana) |
| Holy: Light's Vigil mana cost −20% (all ranks) | 730 / 1,000 / 1,340 | 585 / 800 / 1,070 (game files). A part of Light's Vigil (C-H7, 50%). The live version adopts C-H7 in part |
| Priest: Soul Warding 60%, Penance +100%, Power Infusion on the Priest and on Power Word: Shield | — | The model Priest has none of these spells. Its values are too low |
| Shaman: Riptide 8 sec cooldown and 20% of healing power each tick, a first tick, Chain Heal +50% on a Riptide target, Purification −0.1 to −0.5 sec cast time, Tidal Focus 2–10%, Mana Tide Totem +25% | — | The Shaman heals 28% more in raids and 15% more on one tank (model) |
| Druid | — | No change |
| Warrior: Mortal Strike 150% weapon damage, Spearing Strike gives 15 rage | 100%, a rage cost | Arms is not in the pure average of this document |
| Warrior: Enrage, a 30% chance on each hit taken for +2–10% Physical damage, and a 100% chance on a critical hit for +5–25%, 12 sec | Only a critical hit | The wowsims Protection Warrior takes Enrage 5/5. wowsims already rolls Enrage at 30% on each hit taken: Enrage 5/5 gives +5% threat. Hotfix push 115123 (16 December) gives the critical hit Enrage +5–25% (the game files of 15 December gave 0%). In wowsims master 23a4e1e23, the Warrior gains 0.4% threat on one boss and 3–5% on groups |
| Warrior: Iron Will 3 ranks, 5/10/15% | 5 ranks | No effect on the comparisons |

### Model results after the hotfixes of 15 December

| Case | After 4 December | After 15 December |
| --- | --- | --- |
| Holy, one tank, against the Druid (175%) | 3–10% below | 19–25% above (lower ranks, full Oath of Light bonus on each rank) |
| Holy, raid, against the Druid (175%) | 40–43% below | 8–11% below |
| Holy, raid, against the Shaman (175%) | 18–19% below | 3% below to 1% above |
| Holy, recovery after a large hit, 3 sec (175%) | 2% above the Druid | 34% above the Druid |
| Holy, maximum raw healing each sec on one tank | 1,478 | 2,258 (Druid: 1,312) |
| Protection, threat against the Warrior | 89% (wowsims) | 90% (wowsims master 23a4e1e23, game files of build 71542, pre-raid tank sets of 14 December). The critical hit Enrage gives the Warrior +0.4% |
| Protection, threat against the Druid | 86% (wowsims) | 80% (wowsims master 23a4e1e23). The Druid does not change. The new pre-raid tank sets of 14 December give the Paladin less threat |
| Retribution, against the pure average | 96% (wowsims) | About 96%. Fury in a raid takes no hits, thus Enrage gives it almost nothing |

- **Holy, one tank.** The live lead is above the 20% limit of W14 in fights of 5 and 10 min. Oath of Light on Flash of Light gives most of it. In long fights, the Paladin uses lower ranks with the Oath bonus to use less mana (assumption: the full bonus on each rank).
- **Holy, raids.** Illumination 70% and the cheaper Light's Vigil give most of the gain. The Paladin is near the Shaman, and below the Druid and the Priest.
- **Protection.** The new Enrage gives the wowsims Warrior +0.4% threat on one boss. A tank at the defense cap takes few critical hits, and wowsims already rolled Enrage at 30% on each hit taken. The pre-raid tank sets of 14 December have no crafted class set pieces. With these sets, the Paladin and the Warrior lose threat, and the Druid almost does not change (W28).

## Class changes of 4 and 7 December 2026

Blizzard published a post with class changes on 4 December 2026 ([Blizzard forums](https://us.forums.blizzard.com/en/wow/t/class-tuning-incoming-%E2%80%93-december-4-7/2438971)). The hotfixes go live on 4 December and on 7 December 2026. The post does not give the date of each change. Blizzard says that it tunes the largest outliers, and that more changes come when players have better gear. On 5 December, wowsims master `acf2abe6d0` adds the game data of build 71309 with these hotfixes. The tank and damage values below come from this commit. The healing values come from the model (`models/beta-30-oct/tuning_dec4.py`).

| Change | Before | Result |
| --- | --- | --- |
| Paladin: Righteous Fury +80% to all threat | +33% | The value of the alternative C25a. The live version adopts it. Holy threat keeps its additional 90% |
| Paladin: Seal of Fury, Judgement of Fury and Holy Shield damage −18% | — | Seal of Fury: 29 damage + 8.2% of spell power (was 35 + 10%). Holy Shield rank 4: 181 damage (was 221). These three give about half of the threat of the tank (wowsims) |
| Paladin: Seal of Fury converts 100% of its damage into an absorb | 50% | The live tank takes 8% less damage, with Improved Righteous Fury (wowsims) |
| Paladin: Improved Righteous Fury 4/8/12% | 3/6/9% | With Iron Creed: about −17% damage taken (was −14.5%, W7) |
| Holy: Holy Shock base healing +20% | — | The game data applies it to the base heal only. The healing power part does not change (rank 1: 132 to 142, was 110 to 118) |
| Holy: Oath of Light benefits +50% | +400 / +115 / +229 | +600 / +175 / +345. At 715 healing power: Holy Light +29%, Flash of Light +28%, Holy Shock +50% on the Oath target |
| Druid: Maul threat ×1.2, Lacerate ×1.5 (weapon damage) and ×2.3 (bleed), Primal Bite ×2.1 | ×1.75, ×10/3, ×10/3, ×3 | The Druid loses 22% threat (wowsims). Lacerate also deals 20% weapon damage for each stack (was 10%) |
| Druid: Natural Reaction dodge 2–10%, Thick Hide 1/2/3 armor for each level | 1–5%, 0.66/1.33/2 | The Druid takes 2% less damage in wowsims (318 → 312) |
| Hunter: Arcane Shot −30%, Hunter's Mark 90, Trueshot Aura 90, Lone Wolf 15%, Volley 30 sec cooldown, Summon Hawk −25% | — | The Hunter loses 8% in wowsims (937 → 861). In wowsims since master `d84705537` |
| Rogue: Eviscerate +11%, poisons +20–35%, Rupture +18%, Mutilate, Aggression, Hemorrhage | — | The Rogue gains 22% in wowsims (876 → 1,072). In wowsims since master `acf2abe6d0` |
| Shadow Priest, Elemental and Enhancement Shaman: more damage | — | Not in the pure average of this document |
| Warrior | — | No change |

### Model results after the hotfixes of 4 December

| Case | Before 4 December | After 4 December |
| --- | --- | --- |
| Protection, threat against the Warrior (wowsims) | 73% | 89% (Redoubt, C-P1: 92%) |
| Protection, threat against the Druid (wowsims) | 55% | 86% (Redoubt, C-P1: 88%) |
| Protection, damage taken each sec, live tank (wowsims) | 282 | 260 (−8%) |
| Holy, one tank, against the Druid (175%) | 10–16% below | 3–10% below |
| Holy, raid, against the Druid (175%) | 40–43% below | 40–43% below |
| Holy, recovery after a large hit, 3 sec (175%) | 8% below the Druid | 2% above the Druid |
| Holy, maximum raw healing each sec on one tank | 1,368 | 1,478 (Druid: 1,312) |
| Retribution, against the pure average (wowsims, fresh level 60) | 98% | 96% (926 against 963, wowsims master cda92b2e9 of 14 December, pre-raid sets with no crafted class set pieces). wowsims has the Hunter and Rogue changes (W15) |

- **Protection.** The tank gap (W28) decreases from 27 to 11 points against the Warrior. The Druid now has 104% of the Warrior threat. The wowsims master of 4 December also has a new Warrior rotation: +3.7% before the hotfixes.
- **Holy.** At 715 healing power, the live Oath of Light now gives about +30% on Holy Light and Flash of Light, and +50% on Holy Shock.
- **Exact values.** The game data of build 71309 gives the exact values. Seal of Fury, Judgement of Fury and Holy Shield do 18–19% less damage. Oath of Light gives +600 / +175 / +345. The healing model uses +172.5 / +343.5: the difference is less than 1 point. The first patch of 4 December used −18% and gave the live tank 1% more threat (1,789).

## Development notes of 2 November 2026

Blizzard published the development notes on 3 November 2026 ([Blizzard forums](https://us.forums.blizzard.com/en/wow/t/wow-forever-beta-development-notes-%E2%80%93-updated-november-2/2360696/9)). They give all changes since 15 October. Most Paladin changes are the beta trees of 30 October (next section). Client build 1.60.1.70755 (hotfix push 113578, 3 November 2026) has the two Retribution changes. The other changes in this table are not in its game files yet. A test on the live realms must confirm them.

| Change in the notes | Game files (1.60.1.70755) | Result |
| --- | --- | --- |
| Two-Handed Weapon Specialization: +2/4/6% Holy and Physical damage | In the game files since build 70755 | With the Vengeance change: Retribution +3.5% in wowsims master commit d97252f2a (default set: 906 → 938 DPS, full buffs, 2 min; item pool set on commit 8298ab833: 910; on commit ae9b8c23a: 939; on commit 9f254e8d8, with the Windfury Totem rule: 841; the same on commit 3633d376a; with the set of 12 November on commit 52471a100: 848; with the Hand of Justice change and the set of 12 November, evening, on commit 129fcd89e: 838; with the judgement hotfixes on commit 8c7b5a5f5: 831; with all three judgements ranged: 825; with the Seal procs from the Windfury Totem strike on commit 6084403a9: 882). This is about 97% of the pure average (W15) |
| Vengeance: stacks up to 5 times | In the game files since build 70755 | See the row above. On master of 1 November, the two test flags gave +8.3% (981 DPS). The game data of build 70755 gives less |
| Warrior: Defensive Stance +80% threat (was +30%), Defiance 7/13/20% (was 5/10/15%) | +30%, 15% | The live Paladin tank has 70% of the Warrior threat with the same gear in the model (was 101%), and 71–82% from fresh level 60 to Naxxramas. In wowsims master commit dc09e002f0 (27 November, client 1.60.1.71139), with the item pool tank sets, enchants and set bonuses of 28 November, the full threat consumables with one elixir for each group and Crusader on the weapon, it has 75% (W28, Analysis, Threat). The new rage rules and the Warrior sets of 15 and 16 November give the Warrior more threat (19 November, ad6b13af8: 75%; 18 November, with Revelation on the Paladin weapon: 76%; without the enchants: 72%; 17 November, 6084403a9: 74%; Paladin consumables of 16 November: 64%; first sets of 15 November: 69%; 13 November: 75%; 12 November: 71%) |
| Druid: Bear Form and Dire Bear Form +115% threat (was +50%) | +50% | The live Paladin tank has 77% of the Druid threat with the same gear in the model (was 110%). In wowsims master commit 3633d376a, it had 70%. Master commit 52471a100 (12 November) gives Lacerate 10/3 threat for each point of damage (Druid +43%). The Paladin then has 49% (50% on commits 129fcd89e and 8c7b5a5f5, 47% on commit 6084403a9 with the first sets of 15 November, 48% with the sets of 16 November, 53% with the full threat consumables of 17 November, 54% on commit ad6b13af8). A test at level 60 must confirm this rule (W28) |
| Druid: Gift of the Earthmother removed, Bloom (new), Genesis 10%, Wild Growth 3 sec cast | Earthmother, 5%, no Bloom | Holy on one tank: 1–5% above the Druid in fights of 3 and 5 min, 3–5% below in fights of 10 min (was 3–12% above). Raid: 25–34% below the Druid (was 18–26%). With the Forever Spirit regeneration (review of 24 November 2026): 10–16% below on one tank and 40–43% below in raids (W14, Analysis, Healing) |
| Shaman: Riptide has no direct heal, 12 sec cooldown, −40% mana | Direct heal, 6 sec | Holy in raids: 7–10% below the Shaman (was 8–13%). On one tank: 25–32% above |
| Priest: Binding Heal removed (Holy Binding in its place) | Binding Heal | Raid Priest −1% |
| Most other classes: more damage. Retribution has only the two changes above | — | wowsims master commit 6ee3c30f35 (4 November 2026) has the Warrior, Rogue and Hunter changes: the pure average goes from 770 to 812, and Retribution from 118% to 112%. Master commit 8298ab833 (later on 4 November) adds the Warlock patch of 3 November: the pure average is 809, Retribution stays at 112%. Master commit df57e2571 (6 November) adds 2,447 items and halves the Natural flasks. With a new item search, the pure average is 817 and Retribution 111%. Master commit ae9b8c23a (8 November) adds 362 pool items for a Paladin. With a new item search, the pure average is 861 and Retribution 109%. Master commit 9f254e8d8 (9 November) changes the Windfury Totem rule and adds 262 items. With a new item search, the pure average is 869 and Retribution 97%. Master commit 3633d376a (11 November) adds 464 items, for example Ironfoe. With a new item search, the pure average is 898 and Retribution 94%. Master commit 52471a100 (12 November) adds 69 items. With a new item search, the pure average is 900 and Retribution 94%. Master commit 129fcd89e (12 November, evening) decreases the Hand of Justice and Ironfoe procs. With a new item search, the pure average is 888 and Retribution 94%. Master commit 8c7b5a5f5 (13 November) and the ranged judgements give Retribution −0.6%: the pure average is 887 and Retribution 94%. Master commit 6084403a9 (15 November) makes the Seals proc from the Windfury Totem strike and adds 98 items. With a new item search, the pure average is 910 and Retribution 97%. Master commit ad6b13af8 (18 November) changes the proc rates of many items. With a new item search, the pure average is 931 and Retribution 98% (Destiny). Master commit dc09e002f0 (27 November) adds the crafted class sets of Forever. With new item, enchant and consumable searches, the pure average is 962 and Retribution 98% (Naxxramas: 94%). The Mage changes are not in wowsims yet (W15) |
| Warrior: Slam 15 sec cooldown, Improved Slam −2.5/5 sec | — | Answers the Slam open question |

## Beta trees of 30 October 2026

Hotfix push 113554 (client build 1.60.1.70707) changes the three Paladin trees. Blizzard published the tree changes in the development notes of 3 November 2026 (Sources). The values come from the game files in wowsims Forever (branch `paladin/hotfix-113554-port`, 30 October 2026). Build 70755 (hotfix push 113578, 3 November 2026) keeps these trees. For the Paladin, it changes only Two-Handed Weapon Specialization, Vengeance and Holy Shield rank 4 (wowsims master, commit `d97252f2a`). The talent calculator shows these trees in Live mode.

The proposals now change these trees. The beta adopts six earlier proposals (see Overview). The tables after the model results give player tests of the beta of 18 October.

| Tree | Changes |
| --- | --- |
| Holy | New: Oath of Light (row 4) and Boundless Light (row 5). Removed: Voice of Truth. Holy Power now increases the critical heal bonus of Holy spells by 10–50%. Light's Vigil now heals only. Reverence (2 ranks, 15/30%) goes to row 2. Divine Precision (2 ranks, 4/8%) goes to row 4 with no requirement. Holy Conduit comes from Retribution. Divine Intellect goes to Protection. Unyielding Faith goes to Retribution |
| Protection | New: Stoicism (row 5) and Shieldsworn (row 7). Removed: Improved Seal of Fury and One-Handed Weapon Specialization. Holy Shield goes to row 5. Redoubt gives 6–30% block. Iron Creed has 3 ranks. Shield Specialization has 2 ranks. Swift Judgement is now a second Judgement with a 1 min cooldown. Toughness goes to row 3 |
| Retribution | New: Turn Evil (row 5) and Unsealed Wrath (row 7). Removed: Twist of Light and Instrument of Law. Conviction (3 ranks, 2/4/6%) now applies to all spells and attacks. Two-Handed Weapon Specialization goes to row 4. It increases all Physical damage and decreases threat. Champion of the Light has 5 ranks and decreases the cast time of Hammer of Wrath. Vindication does not increase your Attack Power now |
| Spells | Blessing of Light, Greater Blessing of Light, Salvation and Greater Blessing of Salvation are removed. Righteous Fury also increases all threat by 33%. The Judgement of Fury taunt lasts 3 sec (was 4 sec). Holy Shield rank 1 does 75 damage (was 110). Rank 4 (221 damage, 4 charges) is a level 60 spell since build 70755. Its mana cost is not in the data yet. Light's Vigil has a 40 yd range (was 20 yd) |

### Model results on the beta of 30 October

The models of the Analysis tabs ran again on the new trees, with no proposal. Healing build 38/5/8 and tank build 0/38/13. The scripts are in models/beta-30-oct in the repository.

| Role | Beta of 18 October | Beta of 30 October |
| --- | --- | --- |
| Holy, raid (715 and 900 healing power, 3–10 min) | 19–28% below the Druid | 18–26% below the Druid, 8–13% below the Shaman |
| Holy, one tank | 7–13% below the Druid | 3–12% above the Druid, with Oath of Light on the tank |
| Holy, after a large hit (3 and 6 sec, all cooldowns) | 18–20% below the Druid | 9–18% above the Druid |
| Protection threat, same gear for all tanks | 63% of the Warrior | 101% of the Warrior |
| Protection threat, fresh level 60 to Naxxramas | 65–74% of the Warrior | 102–118% of the Warrior (120–142% with Consecration) |
| Protection mana while it tanks, Blessing of Wisdom | +24 to +39 per sec | +15 to +37 per sec |
| Retribution damage (wowsims test runs) | 824 DPS | 848 DPS (+3%). After the wowsims update of 1 November: 906 DPS. With build 70755 (wowsims master commit d97252f2a): 938 DPS (default set). With the item pool set (commit 8298ab833): 910 DPS. With the item pool set of 8 November (commit ae9b8c23a): 939 DPS. With the Windfury Totem rule of commit 9f254e8d8 (9 November): 841 DPS, the same on commit 3633d376a (11 November). With the set of 12 November (commit 52471a100): 848 DPS. With the Hand of Justice change and the set of 12 November, evening (commit 129fcd89e): 838 DPS. With the judgement hotfixes (commit 8c7b5a5f5, 13 November): 831 DPS, 825 with all three judgements ranged. With the Seal procs from the Windfury Totem strike (commit 6084403a9, 15 November): 882 DPS. With Destiny (commit ad6b13af8, 18 November): 905 DPS, 910 with the enchants of 18 November evening. With Justice Battlegear (commit dc09e002f0, 28 November): 939 DPS. This is about 98% of the pure average at fresh level 60 and 94% in Naxxramas (wowsims of 28 November and model) |

- **Holy Power.** The Holy values use a 175% critical heal. Combat logs confirm this value (wowsims EV-0290, 10 December 2026). Before the notes of 2 November, the Paladin was 1–7% below the Druid on one tank. With the Druid changes of the notes of 2 November: 8–15% below. With the Forever Spirit regeneration (review of 24 November 2026): 10–16% below.
- **Mana.** In raids, mana is still the limit of the Paladin. The best cast plan is almost only Flash of Light.
- **Righteous Fury.** The +33% and Shieldsworn give most of the threat increase.

## Holy talents

| Talent | Result in the beta | Effect on the proposals |
| --- | --- | --- |
| Divine Strength, Divine Intellect | % of base, gear and flat buff stats. Multiplies with Kings | None |
| Healing Light | Increases the full heal, not only the base | None |
| Spiritual Focus | Adds to other pushback resistance (Concentration Aura 35% + 70% = immune) | None |
| Improved Seals | Increases the full damage, not only the base. No effect on Seal of the Crusader | None |
| Unyielding Faith | Diminishing returns not tested | None. The beta of 30 October moves it to Retribution row 3 |
| Reverence | Keeps a % of Spirit regeneration during casts. The 5-second rule starts again when a cast ends | None |
| Purifying Power | Multiplies with Benediction (×0.80 × 0.90) | None |
| Illumination | Returns 50% of the base cost. Cost decreases do not decrease the return | None |
| Divine Favor | Not on the global cooldown | None |
| Divine Precision | The spell hit cap is 18%, with no fixed 1% miss. 3/3 gives the full cap | None |
| Holy Shock | Damage uses spell damage. Healing uses healing power. Both at 42.9% | None |
| Consecrated Ground | Increases all your Holy damage on those targets, also Retribution Aura and Consecration | None |
| Light's Vigil | 3 ranks: 730, 1,000 and 1,340 mana. Rank 3 heals each party member for 684–724 | None |

## Protection talents

| Talent | Result in the beta | Effect on the proposals |
| --- | --- | --- |
| Toughness | Only armor from items. Nothing from Devotion Aura, scrolls, elixirs, potions or Mark of the Wild | None |
| Redoubt | A blocked hit can start it without the use of a charge | Redoubt (C-P1) keeps the proc |
| Precision | Melee, ranged and spell hit. Each ability uses the correct hit type | Confirms it as the shared hit talent |
| Anticipation | A raid boss stops critical hits at 440 Defense. Anticipation gives 20 | The stat targets use this cap |
| Improved Seal of Fury | The mana return does not change with the rank of the Seal. The mana gives no threat | Removed by Shoulder the Burden (C-P5) |
| Improved Righteous Fury | Applies after armor. Multiplies with Iron Creed (×0.94 × 0.91, about −15% in total) | None. See W7 |
| Shield Specialization | Multiplies Shield Block Value. Mana return is 4%. The mana gives no threat | Stays the main mana source. Shieldsworn adds a return on each Holy Strike |
| Sacred Duty | % of total Stamina, multiplies with Kings. Decreases the cooldowns of Forbearance spells | None |
| Swift Judgement | Not on the global cooldown | None |
| One-Handed Weapon Specialization | Melee attacks, Seals, Judgements, Holy Strike and the Twist of Light Echo | None |
| Templar's Bulwark | An absorb, not a heal. Mortal Strike effects do not decrease it | None |
| Reckoning | Stored attacks hit with the next melee hit. Each can trigger Seals and Judgements | See W6 |
| Iron Creed | Holy Strike threat ×1.90 (Righteous Fury) × 1.25 | See W7 |
| Holy Shield | Threat ×1.90 (Righteous Fury) × 1.20. More tests are necessary | None |

## Retribution talents

| Talent | Result in the beta | Effect on the proposals |
| --- | --- | --- |
| Benediction | Its cost decrease multiplies with Purifying Power, Holy Conduit and Twist of Light | None |
| Holy Conduit | With Benediction, Consecration costs ×0.60 × 0.90 | None |
| Conviction | Also applies to damage Seals and Hammer of Wrath | Conviction (C-R1) adds only Holy Shock, Exorcism, Consecration and heals |
| Vindication | About 5 procs each minute. Ranks: −67/136/204 Attack Power on the target and +1/2/3% on you | None. The beta of 30 October removes the Attack Power buff |
| Sanctified Judgement | Returns 60% of the base cost of the Seal, before talent cost decreases: 126 mana for Seal of Command with Benediction and Twist of Light | The mana models use 126 |
| Pursuit of Justice | 15% at 2/2. Better than the 8% boot enchant | On the watch list (W1) |
| Eye for an Eye | Uses the damage taken after armor and resistance | None |
| Sacred Arbiter | +20% Holy Strike damage. Refreshes Light, Wisdom, Justice and Crusader | None |
| Two-Handed Weapon Specialization | Melee attacks, Seals, Judgements, Holy Strike and the Twist of Light Echo | None. The beta of 30 October moves it to row 4 (adopted) |
| Vengeance | Multiplies with other % damage. Critical hits from procs add stacks | None |
| Repentance | Diminishing returns category not tested | None |
| Instrument of Law | Rank 2 makes Hammer of Wrath instant. The threat decrease multiplies with Salvation | None |
| Twist of Light | More tests are necessary. With Benediction, Seals cost ×0.72 | None |

## Spells

| Spell | Result in the beta | Source |
| --- | --- | --- |
| Holy Strike | Uses normalized weapon damage. The Holy part uses 0.429 × weapon %: 21.45% of spell power at rank 8. Does not trigger Seal of Fury, Righteousness or Command. Triggers Seal of Light, Justice and Wisdom | Player tests |
| Seal of Fury | 35 Holy damage + 10% of spell power for each hit (rank 7). Improved Seals multiplies the full hit: 40.25 + 11.5% of spell power. No Attack Power. Critical hit: ×2 damage, with a separate roll. Cannot miss | Player tests; game files (flat 35, spell 20418) |
| Seal of Righteousness | 10% of spell power with a one-handed weapon, 12% with a two-handed weapon. Weapon speed has no effect | Player tests; patch note, 16 October |
| Seal of Command | 29% × 70% weapon damage = 20.3% of spell power. 7 procs each minute. Uses the melee hit table | Player tests |
| Judgement of Fury, Righteousness and Command | 42.9% of spell power. Melee hit table. Critical hit: ×2 damage. Judgement of Command: ×2 damage against a stunned target | Player tests; patch note, 16 October |
| Judgement of Fury | The damage hits before the taunt. The taunt copies the top threat. The threat from the damage is not added. The taunt does not remove Judgement of the Crusader | Player tests |
| Judgement of the Crusader | The bonus uses the coefficient of each spell, as spell power does. Seal of Command receives the full 29% | Player tests |
| Consecration | 0.042 of spell power for each tick (33.6% for each target). First 4 enemies only. Ticks can be critical hits (×1.5) | Patch note, 16 October; player tests |
| Retribution Aura | 6% of spell power | Patch note, 8 October |
| Holy Shield | The spell power coefficient is not known. Classic: 5% for each block | Classic data |
| Mana return | Mana from Shield Specialization, Improved Seal of Fury and Sanctified Judgement gives no threat | Patch notes, 8 and 16 October |
| Rage | Rage from damage taken was repaired on 8 October. It uses 20–40% armor, related to level. Critical hits give ×2 rage. Bear Form: ×1.5 threat | Patch note, 8 October |
| Lay on Hands | Heals for your maximum health. Drains all your current mana. The drain does not stop mana regeneration. 20 min cooldown (Classic: 1 hour). Ranks 2 and 3 restore 250 and 550 mana to the target | Forever spellbook (client data); player tests |
