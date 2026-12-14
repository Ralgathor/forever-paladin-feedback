# Healing

**Question.** How well does the Holy Paladin heal against the other healers of Forever: Priest, Druid and Shaman?

The design goal of Holy is a healer for long fights and the best healer on one target. It does not need to be the best raid healer. This tab has the values of two Holy talent proposals, Reverence 25/50% (C-H1) and Light's Vigil (C-H7), and of Oath of Light 30% (C-H8, withdrawn on 4 December 2026). Part 12 has the values of Holy Power stacks (C-H9) and Sealed Strike (C-H11), both withdrawn, and of the Oath of Light proposal (C-H12). The other values are for the live Holy Paladin.

All values are healing each sec after overhealing, at 715 healing power, from the healing model. A critical heal heals for 175% (Holy Power 5/5, main hypothesis since 3 November). All healers have the same gear. Part 10 gives each healer a set from the level 60 item pool.

**Review of 24 November 2026.** A check against the DoubleZug healer sheets (November 2026) and the game data of wowsims Forever corrected two model inputs. Spirit regeneration now uses the Forever formula (6.25 + Spirit/8 mana each sec, all classes), not the Classic formulas. Wild Growth now uses the game files. The Druid gains 5–8%, and the Paladin 1–3%. Against the Druid, the Paladin is 1–3 points lower.

The Druid, Shaman and Priest values use the development notes of 2 November 2026. Druid: Gift of the Earthmother is removed, Bloom (new) takes its place, Genesis gives 10% (was 5%), Wild Growth has a 3 sec base cast. Shaman: Riptide has no direct heal, a 12 sec cooldown (was 6 sec) and a 40% lower mana cost. Priest: Binding Heal is removed. The game files of client 1.60.1.70755 (3 November 2026) do not have these changes yet.

## Short answer

- **Hotfixes of 4 December 2026 (part 11).** Oath of Light heals about 50% more, and Holy Shock has 20% more base healing. The live Paladin is now 3–10% below the Druid on one tank, and 1% below to 3% above with Reverence 50% (C-H1). Raids do not change. Parts 1 to 10 use the values before these hotfixes. Oath of Light 30% (C-H8) is withdrawn.
- **Hotfixes of 15 December 2026 (part 12, estimate).** Holy Shock, Oath of Light, Infusion of Light, Illumination and Light's Vigil change. The live Paladin is now 19–25% above the Druid on one tank, and 8–11% below it in raids. The model now uses the lower ranks of Flash of Light, Holy Light and Holy Shock, with the full Oath of Light bonus on each rank (review of 12 December). The live version adopts 20% less mana on Light's Vigil (C-H7, in part). Reverence 50% (C-H1), the rest of C-H7 and Holy Power stacks (C-H9) are withdrawn: they put the one-tank lead above the 20% limit or the raid healing above the Druid.
- **On one tank, the Druid is first.** The Paladin is 10–16% below the Druid. It is 10–14% above the Shaman and the Priest. This is not the design goal of Holy (W14).
- **After a large hit on the tank, the Druid is first with all cooldowns:** the Paladin is 8% below in the first 3 sec. With short cooldowns only, the Paladin is first: 11% above the Druid.
- **In raids, the Paladin is the weakest healer:** 40–43% below the Druid, 18–19% below the Shaman and 39–45% below the Priest. Light's Vigil (C-H7) gives the raid healing.
- **Why the Paladin is weak in raids.** Oath of Light helps only one ally. The Priest has Prayer of Mending. The Druid has Bloom and Genesis on each heal over time.
- **Why the Druid gains.** Bloom heals for 100% of Spirit each time a Rejuvenation or Regrowth ends, and Genesis now gives +10%. These gains are larger than the loss of Gift of the Earthmother.
- **The Paladin has the least mana.** Reverence keeps only 30% of the Spirit regeneration during casts. The other healers keep 50%. Reverence 50% (C-H1) gives the same 50%.
- **The results use the 175% hypothesis.** Holy Power can change them. At 225%, the Paladin is 0–7% below the Druid on one tank. A live test must give the real value (Open items).
- **Light's Vigil (C-H7) is the raid proposal (2 December).** The live spell with a 50% mana cost: 365 / 500 / 670 mana for ranks 1 / 2 / 3 (live: 730 / 1,000 / 1,340). Raid: +24 to +25 points. With Reverence 50% (C-H1), the Paladin is 10–16% below the Druid in raids. No change on one tank. From 3 November to 2 December, C-H7 was a buff on Holy Shock (withdrawn, see Withdrawn ideas).
- **Reverence 50% (C-H1) is the Holy proposal for mana (2 November).** It gives +4 to +6 points in raids. On one tank, the Paladin is then 5–8% below the Druid. It has no link to critical heals. Lingering Light (C-H2) is withdrawn.
- **Oath of Light 30% (C-H8) was the one-tank proposal from 3 November to 4 December 2026 (withdrawn, part 11).** It gives 30% to Holy Light, Flash of Light and Holy Shock on the Oath target, in place of the flat values. With Reverence 50% and Light's Vigil, the Paladin is 0–4% above the Druid on one tank. No change in raids. At 225%, the value is 20%.
- **The same gear is not neutral (part 10).** In sets from the level 60 item pool, the Druid has 905 Spirit. The Druid uses Spirit for regeneration, Innervate and Bloom. The Paladin is limited by cast time, not by mana. Then the live Paladin is 59–62% below the Druid in raids and 28–34% below on one tank. With the three Holy proposals: 36–42% and 14–20% below.

## 1. Raid healing

All heals on all targets.

| Healer | 3 min | 5 min | 10 min | 3 min, 900 healing power | 5 min, 900 | 10 min, 900 |
| --- | --- | --- | --- | --- | --- | --- |
| Priest | 938 | 836 | 759 | 1,046 | 931 | 845 |
| Druid | 1,004 | 809 | 715 | 1,058 | 853 | 754 |
| Shaman | 701 | 592 | 512 | 793 | 670 | 579 |
| Paladin, beta of 18 October | 624 | 541 | 462 | 683 | 597 | 511 |
| **Paladin, live version** | **571** | **487** | **416** | **633** | **547** | **468** |

- **The Paladin is last in raids.**
- **It is 9–10% below the beta of 18 October.** Blessing of Light is gone, and a 175% critical heal does not give the loss back.
- **The Paladin casts mostly Flash of Light,** and Divine Favor with Holy Light each 2 min. In fights of 3 min, it also casts about 5 Light's Vigil. Its mana is empty before the end of fights of 3 and 5 min.
- **Oath of Light is not a raid tool.** With Oath of Light on all heals (not possible in the game), the Paladin is still 3–5% below the Shaman.

## 2. One tank

Only the heals on the tank. The tank has Oath of Light. "Maximum" is the raw healing each sec for 30 sec, with no mana limit and all cooldowns ready.

| Healer | 3 min | 5 min | 10 min | 3 min, 900 | 5 min, 900 | 10 min, 900 | Maximum | Maximum, 900 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Priest | 605 | 510 | 441 | 648 | 548 | 474 | 1,289 | 1,375 |
| Druid | 758 | 645 | 591 | 817 | 697 | 639 | 1,312 | 1,412 |
| Shaman | 605 | 508 | 436 | 654 | 549 | 472 | 1,224 | 1,322 |
| Paladin, beta of 18 October | 624 | 541 | 462 | 683 | 597 | 511 | 1,279 | 1,347 |
| **Paladin, live version** | **666** | **578** | **494** | **729** | **638** | **546** | **1,368** | **1,441** |

- **The Druid is first in all fight lengths** (Paladin −10% to −16% at 715, −9% to −15% at 900). The goal (W14) is the best single-target healer, with a lead of 20% or less.
- **The Paladin mana is the limit,** most in fights of 10 min. Reverence 50% (C-H1) decreases the gap to 5–8%. With Reverence 50% alone, the Druid stays first.
- **The Paladin maximum is the highest:** 2–4% above the Druid.
- **The cast plan is almost only Flash of Light,** with Divine Favor and Holy Light each 2 min.
- **Oath of Light 30% (C-H8)** with Reverence 50% gives 771 / 674 / 594 (Druid 758 / 645 / 591): 0–4% above the Druid. At 900 healing power, it is 4–8% above. The maximum is 1,493. See part 7.

## 3. Recovery after a large hit

The healing on the tank in the first 3 and 6 sec after a large hit, with no overhealing. "Long cooldowns" are Divine Favor, Nature's Swiftness and Inner Focus.

Before the hit, each healer heals the tank as usual. Thus, its heals over time are already on the tank at the hit: Renew, Rejuvenation, Regrowth, Riptide and Healing Stream Totem.

| Healer | 3 sec | 6 sec | 3 sec, no long cooldown | 6 sec, no long cooldown | 3 sec, 900 | 6 sec, 900 |
| --- | --- | --- | --- | --- | --- | --- |
| Priest | 3,932 | 7,416 | 3,569 | 7,052 | 4,193 | 7,905 |
| Druid | 6,424 | 10,198 | 3,904 | 7,678 | 6,981 | 11,031 |
| Shaman | 4,750 | 8,054 | 3,361 | 6,664 | 5,119 | 8,689 |
| Paladin, beta of 18 October | 5,024 | 8,232 | 3,947 | 7,155 | 5,337 | 8,745 |
| **Paladin, live version** | **5,940** | **9,339** | **4,346** | **7,744** | **6,297** | **9,891** |

- **With all cooldowns, the Druid is first:** the Paladin is 8% below the Druid after 3 sec and after 6 sec. Divine Favor and Holy Light with Oath of Light heal for about 4,900.
- **With short cooldowns only, the Paladin is first:** 11% above the Druid after 3 sec, 1% after 6 sec. Without Gift of the Earthmother, Rejuvenation and Swiftmend use the full 1.5 sec global cooldown. Bloom does not help in 6 sec.
- **The Paladin is 16% or more above the Shaman and the Priest** after 6 sec, with all cooldowns.
- **At 225%,** the Paladin is first with all cooldowns: 16% above the Druid after 3 sec, 10% after 6 sec.
- **Oath of Light 30% (C-H8), 175%:** 6,334 / 10,034 with all cooldowns (1–2% below the Druid) and 4,595 / 8,294 with short cooldowns only (18% and 8% above the Druid).
- Power Word: Shield is not in the table. It absorbs about 1,100 damage.

## 4. Mana

The mana for a full fight: mana pool, MP5, Spirit regeneration during casts, potions, Mana Tide Totem and class tools.

| Healer | Mana pool | Spirit regeneration during casts (each sec) | 3 min | 5 min | 10 min |
| --- | --- | --- | --- | --- | --- |
| Priest | 7,486 | 24.1 | 20,800 | 28,304 | 47,321 |
| Druid (Innervate on itself) | 7,534 | 27.2 | 26,316 | 34,194 | 59,054 |
| Shaman | 7,810 | 24.1 | 21,124 | 28,628 | 47,645 |
| Paladin | 7,802 | 14.5 | 19,380 | 25,724 | 41,847 |

- **The Paladin has the least mana:** 7% less than the Priest and 26% less than the Druid in fights of 3 min.
- **Spirit regeneration** uses the Forever formula: 6.25 + Spirit/8 mana each sec, the same for all classes (wowsims Forever). All healers have 336 Spirit, the Druid 386 (Living Spirit).
- **The cause is Reverence.** It keeps 30% of the Spirit regeneration during casts. Meditation, Reflection and Mindfulness keep 50%. Reverence 50% (C-H1) fixes this.
- In raids, a Druid often gives Innervate to a Priest. The table gives it to the Druid.

## 5. Healing for each mana point

Two values for each spell: raw healing for each mana point · healing for each mana point after overhealing.

| Healer | Cooldown heals | Other heals |
| --- | --- | --- |
| Priest | Prayer of Mending: 18.5 · 15.7 | Renew 7.2 · 5.4. Greater Heal 6.5 · 4.9. Prayer of Healing 5.2 · 3.4. Flash Heal 4.1 · 3.1 |
| Druid | Tranquility: 11.9 · 7.2. Swiftmend: 9.2 · 7.4. Wild Growth: 6.3 · 3.2 | Regrowth with Bloom 8.6 · 6.5. Rejuvenation with Bloom 8.3 · 6.2. Healing Touch 4.7 · 3.8 |
| Shaman | Healing Stream Totem: 160 · 80. Riptide: 7.0 · 5.3 | Chain Heal 7.5 · 5.6. Healing Wave 6.0 · 4.8. Lesser Healing Wave 4.1 · 3.5 |
| Paladin, raid (no Oath) | Divine Favor and Holy Light: 10.5 · 8.4. Light's Vigil and Holy Shock: 5.5 · 4.2. Holy Shock: 4.8 · 4.1 | Flash of Light 6.6 · 5.6. Holy Light 4.7 · 3.8 |
| Paladin, tank with Oath | Divine Favor and Holy Light: 12.5 · 10.0. Light's Vigil and Holy Shock: 5.4 · 4.1. Holy Shock: 4.4 · 3.8 | Flash of Light 7.8 · 6.6. Holy Light 5.7 · 4.5 |
| Paladin, tank with Oath of Light 30% (C-H8) | Divine Favor and Holy Light: 13.6 · 10.9 | Flash of Light 8.5 · 7.3. Holy Light 6.2 · 4.9 |

- **On the tank, Flash of Light** heals 7.8 for each mana point. The Druid heals over time give 8.3–8.6 with Bloom. With Oath of Light 30% (C-H8), Flash of Light gives 8.5.
- **In raids, Flash of Light (6.6) is about equal** to Greater Heal and Healing Wave. Chain Heal (7.5) and the Druid heals over time (8.3–8.6 with Bloom) cost less for each heal. The Priest also has a strong cooldown heal: in fights of 3 min, Prayer of Mending gives 43% of the Priest healing. Swiftmend gives 12% of the Druid healing.
- **Riptide is now weaker.** It has no direct heal. In raids, the Shaman cast plan uses Chain Heal and no Riptide.
- **Divine Favor and Holy Light** is the most efficient Paladin heal, but only once each 2 min.

## 6. Holy Power: 175%, 200% or 225%

The Holy Power text says: "increases the critical heal bonus of Holy spells by 50%". A normal critical heal heals for 150%. The text has three possible meanings:

- **175% (main hypothesis since 3 November):** +50% of the bonus, the rule of Ruin and Elemental Fury. This is the general view of the players.
- **200% (main hypothesis from 1 to 2 November):** +50 points on 150%.
- **225% (main hypothesis on 2 November):** ×1.5 on the full critical heal. This is the wowsims value.

**Why the three cases.** The game files give Holy Power the aura A_MOD_CRITICAL_HEALING_AMOUNT (+10/20/30/40/50%). No other spell in the Forever files has this aura. All other talents that change the critical size use the critical damage bonus modifier. Examples: Ruin, Elemental Fury, Ice Shards, Arcane Mind, Shadowform, Impale, Lethality, Mortal Shots and Vengeance. They give +100% of the bonus: a 200% critical hit.

- **For 175%.** The tooltip says "critical strike healing bonus". With the Ruin rule and +50%, this gives 175%. The players agree on this value (3 November).
- **For 225%.** The designers did not use the usual modifier. In later game versions, the server multiplies the full critical heal by this aura. wowsims does the same.
- **Against 200%.** It needs the Ruin modifier and +100%. The data has neither.

| Case | Raid against the Druid, 3 / 5 / 10 min | One tank against the Druid, 3 / 5 / 10 min |
| --- | --- | --- |
| **175% (main)** | **−43% / −40% / −42%** | **−12% / −10% / −16%** |
| 200% | −40% / −36% / −39% | −7% / −5% / −12% |
| 225% | −36% / −33% / −35% | −2% / −0% / −7% |

- **At 175% and at 200%,** the Druid is first on one tank in all fight lengths. The design goal is not reached (W14).
- **At 225%,** the Paladin is equal to the Druid on one tank in fights of 3 and 5 min. The Druid stays first in fights of 10 min.
- **The test (Open items):** take Holy Power 5/5, cast Divine Favor, then Holy Light on a target with no Oath of Light. Compare the heal with the tooltip average: 2 times is 200%, 2.25 times is 225%, 1.75 times is 175%.

## 7. Options examined

Reverence 50% (C-H1) and Light's Vigil (C-H7) are proposals. Oath of Light 30% (C-H8) was a proposal until 4 December 2026. The other options are withdrawn (see Withdrawn ideas). The values use 175%.

| Option | Raid against the Druid, 3 / 5 / 10 min | One tank against the Druid, 3 / 5 / 10 min |
| --- | --- | --- |
| Live version | −43% / −40% / −42% | −12% / −10% / −16% |
| **Reverence 50% (C-H1, proposal)** | **−39% / −35% / −36%** | **−7% / −5% / −8%** |
| **Light's Vigil 50% cost (C-H7, proposal)** | **−19% / −15% / −18%** | **−12% / −10% / −16%** |
| **Reverence 50% and Light's Vigil (C-H1 and C-H7)** | **−16% / −10% / −12%** | **−7% / −5% / −8%** |
| **Oath of Light 30% (C-H8, proposal)** | **−43% / −40% / −42%** | **−4% / −2% / −9%** |
| **All three Holy proposals (C-H1, C-H7 and C-H8)** | **−16% / −10% / −12%** | **+2% / +4% / +0%** |
| Oath of Light 20% / 25% / 35%, with C-H1 and C-H7 | −16% / −10% / −12% | −6% / −4% / −7%, −2% / +0% / −3%, +6% / +8% / +4% |
| Lingering Light 2/2 (C-H2) | −40% / −36% / −39% | −7% / −6% / −12% |
| Reverence 50% and Lingering Light 2/2 | −36% / −32% / −33% | −2% / +1% / −3% |
| Boundless Light also +15% critical chance for Flash of Light | −37% / −32% / −32% | −12% / −10% / −16% |
| Flash of Light +30% critical chance | −31% / −24% / −22% | −12% / −10% / −16% |

- **C-H1 and C-H2 together** gave 20–25% above the Druid on one tank before the notes of 2 November, past the 20% limit. This was the reason to withdraw them on 31 October. With the notes of 2 November and the review of 24 November, they give 9–14% at 225%, and 3% below to 1% above at 175%.
- **Reverence 50% alone** gives −7% / −5% / −8% on one tank. At 225%, it gives +3% / +6% / +2%, below the limit (+4% / +8% / +4% at 900 healing power).
- **Lingering Light alone** gives about the same raid gain, but its value grows with the critical heal size. At 225% and at 175%, it gives +6–7 and +4–5 points on one tank. Reverence gives +5–9 and +5–8 points. Reverence has no link to critical heals, thus it is the proposal (decision of 2 November).
- **Boundless Light for Flash of Light** changes only the raid values, because the tank has Oath of Light.
- **Infusion of Light on all hits (C-H3)** adds nothing in the model, because the Paladin casts almost only Flash of Light.
- **Light's Vigil (C-H7)** gives +24 to +25 points in raids and no change on one tank. With Reverence 50%, the Paladin is 10–16% below the Druid in raids. The party heal has 25% overhealing, because the healer casts it after party damage. With 50% overhealing, the Paladin is 33–35% below the Druid.
- **Oath of Light 30% (C-H8)** is the smallest value of the model that puts the Paladin at or above the Druid on one tank in all fight lengths at 175%. At 900 healing power, it gives +4% / +8% / +5%. At 225%, it gives +12% to +16% (900: +16% to +20%), at the 20% limit. Thus at 225%, the value is 20%: +3% to +7% (900: +7% to +11%). Oath of Light helps only one ally, thus the raid values do not change. Model: `models/beta-30-oct/oath_light_ch8.py`.
- **The cost of 50% uses 175%.** At 225%, C-H7 with Reverence 50% gives −5% / +2% / −1% against the Druid in raids. No change is necessary. Model: `models/beta-30-oct/light_vigil_ch7.py`.

**Light's Vigil: options examined (3 November)**

The values are raid healing against the Shaman, 3 / 5 / 10 min, without Reverence 50%. The first five rows use 175% (live: −19% / −18% / −19%). The other rows use 225% (live: −8% / −7% / −9%): they were examined before the decision of 3 November. The C-H7 rows use 50% overhealing on the party heal, as Wild Growth.

| Option | Raid against the Shaman | Why not the proposal |
| --- | --- | --- |
| Buff on Holy Shock, 6 sec, 3 stacks, party heal 60% (C-H7 of 3 November) | +13% / +19% / +23% | Proposal from 3 November to 2 December. Withdrawn: Holy keeps the live design |
| The same, party heal 35% / 50% | −2% / +1% / +3% and +7% / +12% / +15% | Smaller raid value. Decision of 3 November: 60% at 175% |
| The same, party heal 70% | +19% / +26% / +31% | With Reverence 50%, the Paladin is equal to the Druid in fights of 5 and 10 min (−3% / −1%) |
| The same, 8 sec cooldown, party heal 70% | +10% / +15% / +19% | Fewer and larger heals. Smaller value in fights of 3 min |
| Live spell, instant, 20 sec cooldown | +11% / +18% / +21% | Still two casts for one party heal |
| Light's Vigil releases your Seal on the party of an ally (Seal of Light: party heal) | +13% / +20% / +23% (15 sec cooldown) | Three Seals have no model. It consumes the Seal |
| Heal over time on the party, Holy Shock ends it for a burst | +22% / +20% / +18% (75% cost, 1.5 × the live heal) | Small changes in cost give large changes in value. Close to Swiftmend (Druid) |
| Stacks from heals on the Oath target, Holy Shock uses them (3 stacks) | +15% / +20% / +18% | The value depends on how much the Paladin heals one target (+5% to +29%) |
| Charges from critical heals, Judgement and Holy Strike (3 charges) | +20% / +22% / +21% (melee), +13% / +16% / +14% (ranged) | Critical heals give a random number of charges. Ranged Paladins receive 5–7% less |
| Charges as above, Holy Shock critical heals also give a charge | +23% / +22% / +22% (party heal 20%) | A loop: about 6 Holy Shocks from 3 charges. Holy Shock replaces Flash of Light |
| Live spell + your Holy damage heals the party of the target | about +10% | The value depends on spell damage from items. Close to a later-expansion healer |

## 8. Inputs of the model

**Gear and buffs**

- 715 healing power, 315 Intellect, 249 Spirit, 40 MP5, 4% spell critical chance. Parts 1 and 2 also give 900 healing power.
- Raid buffs give stats, mana and +3% spell critical chance. Each healer has 117 MP5.
- One major mana potion each 2 min (1,800 mana) and one Mana Tide Totem each 5 min (1,160 mana).
- Mana pool: Classic base mana plus 15 mana for each Intellect point. Spirit regeneration: 6.25 + Spirit/8 mana each sec for all classes (Forever, wowsims `sim/core/mana.go`). Before 24 November, the model used the Classic 1.12 formula of each class.

**Paladin build (38/5/8)**

- Holy: Healing Light 3/3 (+12%), Reverence 2/2, Illumination 5/5, Divine Favor, Holy Shock, Holy Power 5/5, Boundless Light 2/2, Light's Vigil, Purifying Power 1.
- Divine Intellect 5/5, Benediction 5/5, Conviction 3/3 (+6% critical chance). Base spell critical chance 3.5% (game files).
- Oath of Light on one ally: Holy Light +400, Flash of Light +115, Holy Shock +229. Oath of Light (C-H8): +30% to the three heals, on the full heal.
- Boundless Light 2/2: Holy Shock +30% critical chance on an ally with no Oath of Light.
- Light's Vigil rank 3: 1,340 mana. The next Holy Shock heals each party member for 684–724 (704 + 14.3% of healing power, game files at level 60).

**Other healers**

- Druid: Gift of Nature, Improved Rejuvenation, Genesis 5/5 (+10%), Improved Regrowth, Bloom (100% of 386 Spirit when a Rejuvenation or Regrowth ends), Nature's Splendor, Naturalist 5/5 (Wild Growth 2.5 sec). Wild Growth rank 3: 97 each sec for 7 sec on 5 targets, 6.6% of healing power each tick (game files). No Gift of the Earthmother: Rejuvenation and Swiftmend use the 1.5 sec global cooldown.
- Priest: Prayer of Mending, no Penance. Binding Heal is removed. Holy Binding heals only the Priest: the model does not count it.
- Shaman: Purification, Healing Way, Tidal Mastery. Riptide: no direct heal, 12 sec cooldown, 205 mana.

**Rules**

- **Cast plan.** A linear program finds the best mix of casts for the mana and the fight length.
- **Critical ticks.** In Forever, each tick of a heal over time can be a critical heal. The model gives each tick the critical chance of the class.
- **Raid and one tank.** "Raid" counts all heals. "One tank" counts only the heals on the tank.
- **Overhealing.** Flash of Light 15%, Holy Light 20%, Holy Shock 15%, Light's Vigil 25% (also with C-H7), Prayer of Mending 15%, Renew, Greater Heal and Binding Heal 25%, Regrowth and Rejuvenation 25%, Swiftmend 20%, Tranquility 40%, Wild Growth 50%, Riptide and Chain Heal 25%, Healing Wave 20%, Healing Stream Totem 50%.
- **Not in the model.** Power Word: Shield, Divine Aegis, Inspiration, Ancestral Healing, Lay on Hands and Nature's Swiftness.

## 9. Method and limits

- **Source.** The model uses the method of the DoubleZug sheets for the Forever healers. Three reviews corrected it (22 October 2026). A check against the game files in wowsims Forever (23 October 2026) corrected the Paladin critical chance, Regrowth and Chain Heal. A check against the DoubleZug sheets of November 2026 and the wowsims game data (24 November 2026) corrected the Spirit regeneration and Wild Growth. The spell values of the model are the level 60 values of the game files. The DoubleZug sheets use the level 65 tooltip values (for example Holy Light 1,609, not 1,580): this adds 2–3% to the heals.
- **Scripts.** `models/healing/healing_model.py` (Priest, Druid, Shaman, solver; `NOTES_NOV2` gives the notes of 2 November), `models/beta-30-oct/healing_b2.py` (Paladin), `recovery_b2.py` (part 3), `holy_proposals_b2.py` (part 7), `healing_sens_b2.py` (parts 5, 6 and 9), `light_vigil_ch7.py` and `oath_light_ch8.py` (part 7), `pool_gear_b2.py` and `class_gear_b2.py` (part 10).
- **Holy Power** is the largest open question (part 6). The model uses 175%.
- **Prayer of Mending.** The model gives it 5 targets. With 3 targets, the raid Priest gives 777, not 938.
- **Omen of Clarity.** With 2 free Wild Growth casts each min, the raid Druid gives 1,106, not 1,004.
- **Mana Tide Totem.** With two totems, the raid Shaman gives 733, not 701.
- **Swiftmend.** A player test shows that it does not remove the heal over time. If it does, the Druid gives 993 in raids and 689 on one tank.
- **Nature's Splendor** needs 11 Balance points. Without it, the Druid gives 887 in raids and 710 on one tank.
- **Bloom.** The model gives Bloom to each Rejuvenation and Regrowth that ends at its full duration, with the critical chance of the Druid. The value of Bloom depends on the Spirit of the Druid (386 in the model, 905 in part 10).
- **Chain Heal** keeps the Riptide bonus of the DoubleZug sheet: 90% of the heals land on a Riptide target. The model keeps it also when the raid plan casts no Riptide. This gives the Shaman a little too much.
- **Classic tick rule.** With no critical ticks, the Paladin is 17–18% below the Shaman and 38–41% below the Druid in raids. On one tank, it is 8–14% below the Druid.
- **Overhealing** values are estimates. They change with the raid and the healer tasks.
- **Oath of Light.** The model puts all tank heals on the Oath target. With two tanks, only one has the Oath.
- **Oath of Light 30% (C-H8) and Healing Light.** The model multiplies the two: ×1.12 × 1.30 on the Oath target. If the game adds them (+42%), 30% has the value of 26.8%. The Paladin is then −1% / +2% / −2% against the Druid on one tank at 175% (900 healing power: +2% / +5% / +2%).
- **Light's Vigil.** The model gives the Paladin a full party of 5.
- **No wowsims check.** wowsims Forever has no Holy heal rotation and no Druid or Shaman heals. The earlier check (beta of 18 October) found the Paladin model within −4.3% to +5.3% of wowsims.

## 10. Gear from the item pool

Parts 1 to 9 give all healers the same gear. That gear has little Spirit (336). The Druid uses Spirit three times: regeneration, Innervate and Bloom. In raids, the Druid is limited by mana. The Paladin is limited by cast time: it casts all the fight. Thus more Spirit helps the Druid, and it does not help the Paladin.

This part gives each healer a set from the level 60 item pool, with the same rules for all. Model: `models/beta-30-oct/pool_gear_b2.py`.

- **Item pool.** The rules of the matched sets: launch items of item level 63 or less. No raid or world boss drop, no PvP item, no Revered or Exalted reputation reward. Armor and weapons by class. Enchants with the same rules. Dungeon set bonuses: 3 pieces +18 healing, 6 pieces +8 MP5.
- **Set choice.** A search slot by slot on the model value: the mean of raid and one tank healing in a fight of 5 min. The search also tries pairs of a one-hand weapon and an off hand. The Paladin set uses the live talents.
- **Totals.** Base stats, talents and buffs from the game files (wowsims Forever), with the buffs and consumables of the DoubleZug profiles for all classes. Blessing of Kings ×1.10, the class Intellect talent ×1.10, Dark Inspiration ×1.15 Spirit. Druid: Living Spirit ×1.15 Spirit, Mystic Mushroom ×1.05 Spirit (idol). Insight: ×1.20 Spirit (weapon enchant, mean). Brilliant Mana Oil gives 30 healing and 15 MP5 (game files).

| Class | Healing power | Intellect | Spirit | Critical chance | MP5 |
| --- | --- | --- | --- | --- | --- |
| Paladin | 762 | 375 | 355 | 20.8% (with Conviction) | 108 |
| Druid | 506 | 347 | 905 | 14.6% | 86 |
| Priest | 606 (781 with Spiritual Guidance) | 369 | 701 | 16.0% | 82 |
| Shaman | 648 | 378 | 584 | 21.7% | 90 |

| Slot | Paladin | Druid | Priest | Shaman |
| --- | --- | --- | --- | --- |
| Head | Living Crown | Living Crown | Virtuous Crown | Living Crown |
| Neck | Jeweled Amulet of Cainwyn | Jeweled Amulet of Cainwyn | Jeweled Amulet of Cainwyn | Jeweled Amulet of Cainwyn |
| Shoulder | Justice Epaulets | Grovekeeper Pauldrons | Pauldrons of Conviction | Spiritcaller Epaulets |
| Back | Hide of the Wild | Amplifying Cloak | Hide of the Wild | Hide of the Wild |
| Chest | Breastplate of Salvation | Embrace of the Wind Serpent | Truefaith Vestments | Embrace of the Wind Serpent |
| Wrist | Loomguard Armbraces | Bleak Howler Armguards | Wyrmthalak's Shackles | Bleak Howler Armguards |
| Hands | Hands of the Exalted Herald | Feralheart Gauntlets | Virtuous Mitts | Hands of the Exalted Herald |
| Waist | Sash of Mercy | Caretaker's Cord | Penitent's Cinch | Sash of Mercy |
| Legs | Martyr's Legplates | Devout Skirt | Leggings of Conviction | Legplates of the Chromatic Defier |
| Feet | Justice Treads | Feralheart Sandals | Virtuous Sandals | Greaves of The Five Thunders |
| Finger | Fordring's Seal | Ring of Nature's Cycles | Ring of Nature's Cycles | Fordring's Seal |
| Finger | Rosewine Circle | The Postmaster's Seal | Fordring's Seal | Ring of Nature's Cycles |
| Trinket | Burst of Knowledge | Ankh of Life | Ankh of Life | Burst of Knowledge |
| Trinket | Mindtap Talisman | Lucky Shovelnose Tuft | Lucky Shovelnose Tuft | Uther's Strength |
| Main hand | Hammer of the Grand Crusader (two-hand) | Gift of the Elven Magi | Gift of the Elven Magi | Gift of the Elven Magi |
| Off hand | none | Penelope's Rose | Penelope's Rose | Penelope's Rose |
| Relic | none | Mystic Mushroom | Bonecreeper Stylus (wand) | none |
| Weapon enchants | +healing | Insight, Wisdom (off hand) | Insight, Wisdom (off hand) | Insight, Wisdom (off hand) |

| Healer, item pool sets, 175% | Raid, 3 / 5 / 10 min | One tank, 3 / 5 / 10 min |
| --- | --- | --- |
| Druid | 1,397 / 1,148 / 1,070 | 891 / 768 / 730 |
| Priest | 991 / 906 / 842 | 663 / 583 / 525 |
| Shaman | 695 / 607 / 543 | 616 / 536 / 476 |
| **Paladin, live version** | **545 / 470 / 405** | **639 / 556 / 479** |
| Paladin, Light's Vigil (C-H7) | 765 / 644 / 556 | 639 / 556 / 479 |
| Paladin, C-H7 and Reverence 50% (C-H1) | 798 / 684 / 593 | 678 / 599 / 528 |
| Paladin, C-H7, C-H1 and Oath of Light 30% (C-H8) | 798 / 684 / 593 | 745 / 659 / 581 |

| Paladin against the Druid, item pool sets | Raid, 3 / 5 / 10 min | One tank, 3 / 5 / 10 min |
| --- | --- | --- |
| **Live version, 175%** | **−61% / −59% / −62%** | **−28% / −28% / −34%** |
| C-H7, 175% | −45% / −44% / −48% | −28% / −28% / −34% |
| C-H7 and C-H1, 175% | −43% / −40% / −45% | −24% / −22% / −28% |
| C-H7, C-H1 and C-H8, 175% | −43% / −40% / −45% | −16% / −14% / −20% |
| Live version, 225% | −57% / −55% / −58% | −21% / −20% / −28% |
| C-H7 and C-H1, 225% | −36% / −33% / −38% | −16% / −14% / −20% |

- **With gear from the item pool, the Druid is far ahead.** The live Paladin is 59–62% below in raids and 28–34% below on one tank. With the three Holy proposals: 40–45% below in raids and 14–20% below on one tank.
- **Insight.** The weapon enchant Insight (vendor) gives Spirit +100% for 10 sec. A spell cast has a 35% chance to start it, with a 45 sec cooldown. The model uses the mean uptime of 20%: Spirit ×1.20. The Druid, the Priest and the Shaman take it in place of a +healing weapon enchant. The Paladin keeps the +healing enchant.
- **The gap is 1–4 points smaller than with the DoubleZug profiles** (`class_gear_b2.py`: 61–64% below in raids, 31–38% on one tank). The Druid has almost the same Spirit (905, DoubleZug: 878). The Paladin set has more healing power (762, DoubleZug: 623).
- **The Paladin passes the Shaman** with Light's Vigil (C-H7) in raids: +2% to +10%. On one tank, the live Paladin is 4–9% below the Priest and 1–4% above the Shaman.
- **The Druid is limited by mana.** In raids of 5 min, it casts only Regrowth and does not cast for 106 sec. The Paladin does not cast for 11 sec. More healing power or more critical chance helps the Paladin. More Spirit helps the Druid.
- **Limits.** Other procs, use effects and relic effects on spells (librams, totems) are not counted. Some items are world drops (Jeweled Amulet of Cainwyn, Sash of Mercy, Ankh of Life). The database has no source for Ring of Nature's Cycles. The Insight uptime is lower with fewer casts. A set for raids only can be different.

## 11. Hotfixes of 4 December 2026

Blizzard published a post with class changes on 4 December 2026 (Sources). The Druid, Shaman and Priest healers do not change. Script: `models/beta-30-oct/tuning_dec4.py`. The other scripts of `models/beta-30-oct` give the new values with `TUNING=dec4`.

**Changes in the model**

- **Holy Shock:** base healing +20%. The game data of build 71309 applies the +20% to the base value only (320 → 384), not to the healing power part. The model uses the same rule.
- **Oath of Light:** +50%. Holy Light +600, Flash of Light +175, Holy Shock +345 on the Oath target (was +400 / +115 / +229, game data of build 71309). The model uses +172.5 and +343.5, the first estimate from the post. The difference is less than 1 point. At 715 healing power, this is +29% / +28% / +50%. At 900, it is +27% / +25% / +45%.

**Healing model, against the Druid, raid | one tank, 3 / 5 / 10 min**

| Healing power and critical heal | Case | Raid | One tank |
| --- | --- | --- | --- |
| 715, 175% | Live of 4 December | −43% / −40% / −42% | −5% / −3% / −10% |
| 715, 175% | Reverence 50% (C-H1) | −39% / −35% / −36% | +0% / +3% / −1% |
| **715, 175%** | **C-H1 and Light's Vigil (C-H7)** | **−14% / −8% / −11%** | **+0% / +3% / −1%** |
| 715, 175% | C-H1, C-H7 and Holy Power (C-H9) | −4% / +5% / +3% | +10% / +12% / +9% |
| 715, 175% | All Holy proposals (Seal of Wisdom on 50% of the Holy Strikes) | −1% / +9% / +11% | +12% / +15% / +12% |
| 715, 225% | Live of 4 December | −36% / −33% / −35% | +6% / +8% / +0% |
| 715, 225% | C-H1 and C-H7 | −4% / +4% / +1% | +12% / +15% / +10% |
| 715, 225% | C-H1, C-H7 and C-H9 | +10% / +21% / +18% | +25% / +28% / +25% |
| 900, 175% | Live of 4 December | −40% / −36% / −38% | −4% / −2% / −9% |
| 900, 175% | C-H1 and C-H7 | −14% / −8% / −11% | +1% / +4% / +1% |
| 900, 175% | All Holy proposals (550 Intellect) | +1% / +11% / +12% | +14% / +18% / +15% |

- **One tank.** The live Paladin gains 6–7 points (before: 10–16% below the Druid). With Reverence 50% (C-H1), it is at the Druid level. This is the design goal of Holy (W14).
- **Raids.** The live raid values do not change: the raid has no Oath of Light target. Light's Vigil (C-H7) gains about 2 points from the Holy Shock change.
- **Why Oath of Light 30% (C-H8) is withdrawn.** At 715 healing power, the live Oath now gives about the same bonus on Holy Light and Flash of Light, and more on Holy Shock. With C-H1 and C-H7, C-H8 gave 0–4% above the Druid. The live Oath gives 1% below to 3% above.
- **All Holy proposals.** The one-tank lead is 12–15% at 715 healing power and 14–18% at 900 (before: 14–17% and 18–22% with C-H8). This is below the 20% limit (W31).
- **Recovery after a large hit (175%, all cooldowns).** The live Paladin is 2% above the Druid after 3 sec (before: 8% below), and 0% after 6 sec. With short cooldowns only, it is 24% above.
- **Maximum.** The raw healing each sec for 30 sec on one tank is 1,478 (before: 1,368, Druid: 1,312).
- **PvP.** The Paladin can put the Oath on itself. Holy Shock then heals 345 more, and Holy Light 600 more. The instant self-heal increases. Monitor it with W17.
- **Limits.** The post gives "approximately 50%". The model uses ×1.5 on the flat values. Part 10 (item pool sets) uses the values before the hotfixes.

## 12. Hotfixes of 15 December 2026

Blizzard published two posts with class changes on 12 December 2026 (Sources). They go live on 15 December. wowsims does not have them yet. Script: `models/beta-30-oct/tuning_dec15.py`. The other scripts of `models/beta-30-oct` give the new values with `TUNING=dec15` (this includes the hotfixes of 4 December).

**Changes in the model**

- **Holy Shock:** base healing +100%. The model doubles the base of 4 December (384 → 768). The healing power part does not change, as on 4 December. If the base is 640, the raid values are about 4 points lower and the one-tank values 0–2 points lower.
- **Oath of Light:** Holy Shock +600 (was +345), Flash of Light +350 (was +175), Holy Light +600. At 715 healing power, this is +29% / +57% / +56%. At 900, it is +27% / +50% / +52%. Oath of Light has no mana cost now. The model never counted its cost.
- **Infusion of Light:** no charges. Holy Light is 1 sec faster for the full 15 sec. The model uses an uptime of 89%: a critical heal in the last 8 casts, with 23.8% critical chance.
- **Illumination:** 70% of the base mana cost (was 50%).
- **Light's Vigil:** 20% less mana on all ranks (rank 3: 1,072, was 1,340).
- **Lower ranks (review of 12 December).** The Paladin can use each rank of Flash of Light (1–6), Holy Light (1–9) and Holy Shock (1–4). Forever decreases the healing power coefficient of a low heal rank: ×(32 + maximum level of the rank − 60) / 20, from 10% to 100%. wowsims measured this rule in Forever logs on all Priest heals (EV-0243), and Druid Regrowth rank 5 agrees (EV-0274). The model uses the same rule for the Paladin. Oath of Light adds its full flat bonus to each rank, as Blessing of Light did in Classic. This is an assumption: no test shows it yet (Open items). Damage spells keep their full coefficient (EV-0246).
- **Shaman:** Riptide 8 sec cooldown (was 12), 20% of healing power each tick (was 10%) and a first tick on application, Chain Heal +50% on a Riptide target (was 25%), Healing Wave and Chain Heal 0.5 sec faster (Purification 5/5), Tidal Focus 10% (was 5%). Mana Tide Totem +25%: the model gives Mana Tide to all healers.
- **Priest:** Penance +100%, Soul Warding 60%, Power Infusion on the Priest and on Power Word: Shield. The model Priest (DoubleZug build) has none of these spells, thus its values do not change. They are too low.
- **Druid:** no change.

**Healing model, against the Druid, raid | one tank, 175%, 3 / 5 / 10 min**

| Healing power | Case | Raid | One tank |
| --- | --- | --- | --- |
| 715 | Live of 4 December | −43% / −40% / −42% | −5% / −3% / −10% |
| **715** | **Live of 15 December** | **−11% / −8% / −11%** | **+19% / +25% / +25%** |
| 715 | Live of 15 December, top ranks only | −11% / −8% / −11% | +19% / +24% / +16% |
| 715 | Live, Holy Shock base 640 | −15% / −12% / −15% | +17% / +23% / +22% |
| **715** | **Oath of Light (C-H12): critical heals on others heal the Oath target for 100% of Intellect** | **−2% / +2% / −2%** | **+19% / +25% / +25%** |
| 715 | C-H12, 300 Intellect | −5% / −2% / −5% | +19% / +25% / +25% |
| 715 | C-H12, 50% overhealing on the Oath heal | −5% / −1% / −5% | +19% / +25% / +25% |
| 715 | C-H12, 50% / 150% of Intellect | −7% / −3% / −7% and +3% / +6% / +3% | +19% / +25% / +25% |
| 715 | Reverence 50% (C-H1, withdrawn) | −7% / −3% / −6% | +24% / +31% / +32% |
| 715 | Light's Vigil 670 mana (C-H7, withdrawn part) | +7% / +18% / +16% | +19% / +25% / +25% |
| 715 | Holy Power stacks, 5% (C-H9, withdrawn) | +8% / +12% / +8% | +31% / +38% / +37% |
| 715 | Holy Power stacks, 2% | −1% / +2% / −2% | +25% / +31% / +31% |
| 715 | Sealed Strike (C-H11, withdrawn), Seal of Light, 50% of the Holy Strikes | −8% / −4% / −7% | +15% / +21% / +19% |
| 715 | Sealed Strike (C-H11, withdrawn), Seal of Wisdom, 50% of the Holy Strikes | −6% / −2% / −5% | +18% / +25% / +25% |
| 715 | All five Holy proposals of 4 December | +25% / +45% / +51% | +37% / +44% / +44% |
| 900 | Live of 15 December | −12% / −9% / −12% | +18% / +25% / +24% |
| 900 | C-H12, 550 Intellect | 0% / +3% / 0% | +18% / +25% / +24% |
| 715, 200% | Live of 15 December | −5% / −2% / −5% | +25% / +32% / +31% |
| 715, 225% | Live of 15 December | +1% / +5% / +2% | +32% / +39% / +38% |
| 715, 200% | C-H12 | +5% / +8% / +5% | +25% / +32% / +31% |
| 715, 225% | C-H12 | +11% / +15% / +11% | +32% / +39% / +38% |

**One change at a time, 715 healing power, 175%, with the lower ranks**

| Step | Raid | One tank |
| --- | --- | --- |
| Hotfixes of 4 December (Mana Tide +25% for all healers) | −43% / −40% / −41% | −4% / −2% / −5% |
| + Holy Shock base ×2 | −37% / −34% / −35% | −2% / −0% / −3% |
| + Oath of Light | −37% / −34% / −35% | +15% / +21% / +20% |
| + Infusion of Light | −37% / −34% / −35% | +15% / +22% / +21% |
| + Illumination 70% | −22% / −19% / −21% | +19% / +25% / +25% |
| + Light's Vigil −20% | −11% / −8% / −11% | +19% / +25% / +25% |

- **One tank.** Oath of Light on Flash of Light gives 17–23 points. The lead is above the 20% limit (W14) in fights of 5 and 10 min. The one-tank case is limited by time: the Paladin casts Flash of Light on the tank, thus Infusion of Light gives only 0–1 point.
- **Lower ranks.** They change nothing in raids: the Paladin spends its mana on Holy Shock and Light's Vigil, and it waits for mana between them. On one tank, they add 0 / 1 / 9 points. In fights of 10 min, the Paladin casts Flash of Light rank 5 (258 casts) and Holy Light rank 1 (71 casts) with the Oath bonus. Holy Light rank 1 heals about 780 for 35 mana. With the top ranks only, the Paladin waits 49 sec for mana in 10 min. If the Oath bonus is smaller on low ranks, the one-tank values go back to +19% / +24% / +16%.
- **Raids.** The raid case is limited by mana: in 5 min, the Paladin waits 149 sec with no cast. Illumination 70% gives 15 points, and Light's Vigil −20% gives 10 points.
- **Other healers, 715, 5 min.** Raid: Druid 815, Priest 841, Shaman 759 (was 592). One tank: Druid 649, Shaman 586 (was 508), Priest 515. Against the Shaman, the Paladin is 0–4% below in raids (was 18–19% below). Against the Priest, it is 5–16% below in raids.
- **Why Reverence 50% (C-H1) is withdrawn.** The live Paladin is already above the Druid on one tank. C-H1 adds 5–7 points and puts the lead at 24–32%.
- **Why the rest of Light's Vigil (C-H7) is withdrawn.** The live version adopts −20%. With 670 mana, the Paladin is 7–18% above the Druid in raids. Holy is not a raid healer first (design rule 5).
- **Why Holy Power stacks (C-H9) are withdrawn.** They add 12–13 points on one tank. With 2% for each stack, they still add 6 points.
- **Why Sealed Strike (C-H11) is withdrawn (14 December).** Its main use was mana. Illumination 70%, the cheaper Light's Vigil and the lower ranks now give Holy enough mana. With Seal of Wisdom, it gives −1 to 0 points on one tank (before: +2 to +4) and 5–6 points in raids. With Seal of Light, it gives 3–4 points in raids and decreases the one-tank value by 4–6 points.
- **Oath of Light (C-H12, proposal of 14 December).** Each critical heal on a target other than the Oath target also heals the Oath target for 100% of Intellect (438 at 715 healing power). The model adds this heal to each raid spell: one heal for each critical heal, 30% overhealing, no critical chance. Light's Vigil counts each of its critical heals. On one tank, all heals go to the Oath target, thus the values do not change. In raids, the Paladin goes from 899 to 995 healing each sec in 3 min. It is then 2% below to 2% above the Druid, 7–11% above the Shaman and 7% below to 5% above the Priest. The cast mix does not change. A trigger on each cast at 100% makes the model cast Flash of Light rank 4 for the Oath heal, thus the proposal uses critical heals. The raid value stays near the Druid, not 7–18% above it as with Light's Vigil 670 mana.
- **Recovery after a large hit (175%, all cooldowns).** The Paladin is 34% above the Druid after 3 sec (8,602 against 6,424) and 51% after 6 sec. The Shaman is 25% below after 3 sec and 3% below after 6 sec.
- **Maximum.** The raw healing each sec for 30 sec on one tank is 2,258 (4 December: 1,478, Druid: 1,312, Shaman: 1,530).
- **PvP.** With the Oath on itself, Holy Shock heals the Paladin for 600 more. Monitor the instant self-heal with W17.
- **Limits.** The values are estimates from the post. The Holy Shock base, the Infusion of Light uptime and the full Oath bonus on low ranks are assumptions. The model uses the same overhealing for all ranks, thus it gives low ranks too little value. The Oath heal of C-H12 uses 30% overhealing: the real value depends on the damage that the tank takes. The Priest has no Penance in the model. Part 10 (item pool sets) uses the values before 4 December.
