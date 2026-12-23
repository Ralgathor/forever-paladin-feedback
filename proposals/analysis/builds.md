# Builds

**Question.** What are the main builds of each spec and role, with the proposals?

The builds use the proposed trees of calculator version 6 (the live version, with the proposals). All codes open in the calculator with 51 points. A code that starts with "v6p" opens the proposed trees. A code that starts with "b2" opens the live trees. For the full results and stat weights of each spec, see the builds folder of the repository.

**Update of 23 December 2026.** The Holy, Protection and Retribution raid builds have new values from wowsims master fd919354c (21 December). A new check removed each talent to find points with no effect.

## Short answer

- **Each spec has a clear main build.** Each role also has real choices: saves, mana and PvP control.
- **Holy (HB4)** takes all healing talents, and Devoted Sacrifice (C-P11) with 12 Protection points. One build is the best for one tank and for raids, in short and long fights.
- **Protection (PS2)** puts 34 points in Protection for Shieldsworn and all tank talents, with Devoted Sacrifice (C-P11). PI1 is the choice for more threat.
- **Retribution (RB4)** needs 31 points for Unsealed Wrath. The other 20 points go to Holy (Improved Seals) and Protection (Divine Intellect, Precision). At fresh level 60 with no buffs, RB1 with Reverence is better.
- **PvP.** Two builds take Swift Judgement and Hammer of Justice each 45 sec: the Reckoning bomb (0/25/26) and an Unsealed Wrath build (0/20/31).

## 1. Holy

| Build | Points and code | Healing each sec (raid / one tank, 5 min) | What it gives |
| --- | --- | --- | --- |
| **HB4. Healer, proposed trees** | 31/12/8: [`v6p50320215012101251-50122000000000002-0503`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p50320215012101251-50122000000000002-0503) | 469 / 602 | All healing talents, with Oath of Light (C-H12). Devoted Sacrifice 2/2 (C-P11): Lay on Hands drains only 50% of the mana. Guardian's Favor 2/2 (Hand of Protection each 3 min), Sacred Duty 2/2 (Divine Shield −60 sec), Purifying Power 2, Divine Precision 1, Precision 1 |
| HB3. Healer, live trees | 31/8/12: [`b250320215012101251-50012-052300002`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b250320215012101251-50012-052300002) | 460 / 602 | The same healing talents. Guardian's Favor 1, Sacred Duty 2/2, Improved Judgement 2, Pursuit of Justice 2, Purifying Power 2, Divine Precision 1 |

- **Values** come from the Holy sim of wowsims, new in December. They are raw healing: the targets take no damage, thus there is no overhealing. Do not compare them with the healing model (Healing, part 12).
- **The talents do not change with the fight.** The tests used one tank and a raid, in fights of 1, 5 and 10 min. Only the rotation changes.
- **Oath of Light (C-H12)** gives +2–3% in raids and nothing on one tank. In the healing model, with overhealing, it gives 9–10 points against the Druid in raids (Healing, part 12).
- **HB3 and HB4 heal the same as the earlier HB1 and HB2.** HB1 had 9 points with no use for a healer, and HB2 had 2. The new builds put them in saves, dispels and movement speed.
- **One tank.** Oath of Light gives 28–33% of the healing. Reverence and Illumination together give 15–24%.
- **Raids.** Holy Shock gives 7–14%. In long fights, Light's Vigil with Holy Shock, and Holy Shock with Holy Light, give almost the same healing in the sim (1.4% or less). The healing model gives Light's Vigil more value (Healing, part 12).
- **The Retribution points after Benediction** go to Conviction 3/3: +6% critical chance, thus more Illumination mana. It gives 6–8% of the healing.
- **Hybrid builds with the C-H7 of 3 November (withdrawn on 2 December).** With the live design, the hybrid has the live Holy Shock (each 10 sec) and no burst. The values below are for the record. A build with 31 Holy points casts Holy Shock on an enemy each 6 sec (live: each 10 sec). The model gives +36 to +48 damage each sec, for about 49 mana each sec (live: 29). Illumination returns no mana on damage. Without Vengeance and Unsealed Wrath, it stays below the Shockadin SB1 (23/0/28, 854 DPS) and RB1 (942). The risk is the PvP burst: three or four Holy Shocks in one stun (PvP burst check, part 6, and W30).

## 2. Protection

| Build | Points and code | Threat each sec | Damage taken each sec | TMI | What it gives |
| --- | --- | --- | --- | --- | --- |
| **PS2. Raid tank** | 1/34/16: [`v6p01-05302102135015312-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p01-05302102135015312-52233000001) | 1,712 | 237 | 17.5 | Protection: Redoubt 5, Precision 3, Sacred Duty 2, Templar's Bulwark, Shield Specialization 2, Swift Judgement, Improved Righteous Fury 3, Anticipation 5, Holy Shield, Reckoning 5, Iron Creed 3, Shieldsworn, Devoted Sacrifice 2. Retribution: Deflection 5, Benediction 2, Improved Judgement 2, Conviction 3, Sanctified Judgement 3, Sacred Arbiter. Holy: Divine Strength 1 |
| PI1. More threat | 10/31/10: [`v6p05005-3530110213201531-5023`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p05005-3530110213201531-5023) | 1,756 | 241 | 17.6 | Divine Strength 5 and Improved Seals 5. No Benediction, Sanctified Judgement or Sacred Arbiter, and Anticipation 2 |
| Live tank (BS2) | 0/35/16 in the live trees: [`b2-05302102313501531-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102313501531-52233000001) | 1,680 | 253 | 20.1 | Toughness 3, Sacred Arbiter and Sanctified Judgement 3, no Holy points |
| Live tank, more threat (BS1) | 10/31/10 in the live trees: [`b205005-05302102213201531-5023`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b205005-05302102213201531-5023) | 1,711 | 263 | 21.2 | Divine Strength 5 and Improved Seals 5 |
| Live tank, more survival (BS3) | 0/37/14 in the live trees: [`b2-05302102513501531-51233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102513501531-51233) | 1,642 | 248 | 19.6 | Toughness 5, no Sacred Arbiter |

- **Values** come from wowsims with Redoubt (C-P1), Toughness removal (C-P13) and Sanctified Judgement (C-R3): one boss, 3 min, the pre-raid threat set of 14 December and the full threat consumables (Threat, part 6).
- **PS2 against the live BS2.** PS2 has 1.9% more threat, 6% less damage taken and a 13% better TMI. Crushing blows go from 7.2% to 0.9%.
- **Groups.** On 3 and 5 enemies, the gain is small. PS2 and BS2 have the same threat to 0.3%, and the damage taken changes by −1.2% and +0.9%. Crushing blows go from 7.0% to 5.0% on 3 enemies, and from 8.6% to 7.7% on 5 enemies.
- **Threat builds.** In 3 min, PI1 has +2.5% threat against PS2 for 1.8% more damage taken. In 8 min, it has +1.0%. In the live trees, BS1 has +1.9% in 3 min, but 0.4% less threat than BS2 in 8 min. Its mana is low.
- **Survival build (live).** BS3 has 1.9% less damage taken than BS2 for 2.3% less threat. The survival set has more effect: 28% less damage taken for 11% less threat.
- **Survival set.** With this set, the live tank has few crushing blows (1.7%). PS2 then takes 1.4% more damage than BS2, because Toughness is removed.
- **PS2 replaces PS1 and PT1.** PS1 ([`v6p-3530110213501531-53233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-3530110213501531-53233000001)) has Divine Intellect 3 only to open the rows. PS2 takes Devoted Sacrifice (C-P11) and Sacred Duty in its place, with the same threat and damage taken. PT1 ([`v6p-3530110213501531-54233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-3530110213501531-54233)) has no Sacred Arbiter and 2.3% less threat than PS1.
- **Devoted Sacrifice (C-P11)** has no value in the sim: wowsims does not model Lay on Hands.
- **Dungeons.** Dungeon enemies are level 62 or lower and cannot hit with crushing blows. A dungeon tank takes Reach of Law (C-P7) 2/2 for a 20 yard pull: [`v6p-353011021350153102-52233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-353011021350153102-52233) (0/36/15). It can also move Anticipation points to Stoicism or Guardian's Favor.

## 3. Retribution

| Build | Points and code | Raid DPS | PvP burst (one stun) | What it gives |
| --- | --- | --- | --- | --- |
| **RB4. Raid** | 12/8/31: [`v6p050050002-503-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050050002-503-05233011201301351) | 930 | — | Holy: Divine Strength 5, Improved Seals 5, Holy Conduit 2. Protection: Divine Intellect 5, Precision 3. Retribution: Unsealed Wrath, Champion of the Light 5, Vengeance 3, Two-Handed Weapon Specialization 3, Sacred Arbiter, Seal of Command, Repentance, Unyielding Faith 1, Pursuit of Justice 2 |
| RB1. Fresh 60, few raid buffs | 14/6/31: [`v6p050250002-501-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050250002-501-05233011201301351) | 927 | — | The wowsims default build. RB4 with Reverence 2 in place of 2 points of Precision |
| RB2. PvP, Unsealed Wrath | 0/20/31: [`v6p-50322130101000002-05233001211301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-50322130101000002-05233001211301351) | 869 * | About 2,400 | Swift Judgement and Improved Hammer of Justice 3/3 (Hammer of Justice each 45 sec). Guardian's Favor, Sacred Duty, Devoted Sacrifice. Eye for an Eye 1. No Holy points |
| SB1. Shockadin (Holy Shock) | 23/0/28: [`v6p05025210221021--0523330110130033`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p05025210221021--0523330110130033) | 854 * | — | The wowsims Holy Shock build. Holy: Holy Shock, Divine Favor, Improved Seals 5, Consecrated Ground 2. Retribution: Vengeance 3, Champion of the Light 3, Two-Handed Weapon Specialization 3, Sacred Arbiter, Seal of Command. No Unsealed Wrath. See builds/shockadin.md |
| RB3. PvP, Reckoning bomb | 0/25/26: [`v6p-50322130101005002-052330012213013`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-50322130101005002-052330012213013) | 729 * | About 2,070; with 4 stored attacks about 3,630 | Reckoning 5/5, Swift Judgement, Improved Hammer of Justice 3/3, Devoted Sacrifice. Eye for an Eye 2, Repentance, Vengeance 3. No Unsealed Wrath and no Champion of the Light |

- **Raid DPS** comes from wowsims, one boss, 3 min, full buffs. The values with * are older (wowsims commit a0c26b1758 of 29 November 2026, where RB1 has 942 DPS). The wowsims rotation is made for RB1. Thus, the values of RB2 and RB3 are approximate.
- **RB4 against RB1.** In a raid, RB4 has +0.2% on one boss, and +0.6–0.7% on 3 and 5 enemies. The raid buffs fill the mana, thus Reverence has no value.
- **At fresh 60 with no buffs, RB1 is better.** RB4 has 7.8% less damage (290 against 314 DPS), because mana is the limit. With only five raid buffs (Mark of the Wild, Battle Shout, and the Blessings of Kings, Wisdom and Might), RB4 has 0.7–0.8% less damage.
- **Groups.** The same build is the best on 1, 3 and 5 enemies. A build with Consecrated Ground and no Unsealed Wrath has 6% less damage on 5 enemies.
- **The Holy points give the most.** Improved Seals gives +15% on Seals and Judgements. Without Holy points (RB2), raid DPS is 8% lower.
- **SB1 uses the [Shockadin set](https://ralgathor.github.io/forever-paladin-feedback/sets/build-shockadin.html)** (the wowsims Holy Shock set with item pool items, spell damage gear) and its rotation. Thus, its DPS against RB1 is approximate. Holy Shock gives SB1 +12%.
- **PvP burst** values come from PvP burst check. The kept proposals do not change them.

## 4. Points that the rows force

Some builds must put points into talents with little value, to open a deeper row.

| Build | Filler points | Cause |
| --- | --- | --- |
| Holy healer (HB4) | Purifying Power 2, Divine Precision 1 | Light's Vigil needs 30 points in rows 1–6. The healing talents give only 27 points there |
| Raid tank (PS2) | Sacred Duty 2, Devoted Sacrifice 2 | Row 4 needs 15 points in rows 1–3. These points give saves, not threat |
| Raid tank (PS2) | Benediction 2, Sanctified Judgement 3 | Sacred Arbiter needs 15 points in Retribution. They have value only in long fights |
| Retribution raid (RB4) | Sanctified Judgement 3, Unyielding Faith 1, Pursuit of Justice 2 | Champion of the Light needs the points in rows 1–3. These points give 0.4% damage or less in 3 min |

## 5. Method and limits

- **Holy, Protection and Retribution raid builds:** wowsims Forever master fd919354c of 21 December 2026, 3,000 iterations. A talent search, then tests of selected builds with 4 random seeds (`models/wowsims-b2/build_search`). The search gives a good build, not a proven best build.
- **Gear:** the pre-raid sets of 14 December for [Protection Paladin](https://ralgathor.github.io/forever-paladin-feedback/sets/tank-pool-protection-paladin.html) ([survival set](https://ralgathor.github.io/forever-paladin-feedback/sets/tank-surv-protection-paladin.html)) and [Retribution](https://ralgathor.github.io/forever-paladin-feedback/sets/build-retribution.html). Holy uses the wowsims default set. The [Shockadin](https://ralgathor.github.io/forever-paladin-feedback/sets/build-shockadin.html) uses its set of 28 November.
- **RB2, RB3 and SB1:** wowsims commit a0c26b1758 of 29 November 2026, with the sets of 28 November.
- **PvP:** the PvP burst model (`models/beta-30-oct/pvp_burst_b2.py`), one Hammer of Justice stun.
- wowsims does not model Lay on Hands, Shoulder the Burden (C-P5) or Hand of Sacrifice (C4).
- The values come from sims and models, not from combat logs.
- The earlier builds (29 November, and calculator version 5) are in the history of the repository.
