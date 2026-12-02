# Holy

The live version changes most of the Holy tree. Oath of Light, Boundless Light and the new Holy Power give the Paladin its single-target healing. The design goal of Holy is the best healer on one tank. At a 175% critical heal, the Druid has this place (W14). In raids, the Paladin stays below the other healers (see Beta test results). Holy is not a raid healer first, but the live Light's Vigil costs too much mana to work as a group heal. Holy has six proposals. Three have a healing value alone: Reverence 25/50% (C-H1), a cheaper Light's Vigil (C-H7) and Oath of Light 30% (C-H8). Three are from 1 December 2026: a critical chance stack on Holy Power (C-H9), a stronger dispel on Purifying Power (C-H10) and the new talent Sealed Strike (C-H11). The spell changes (C2, C4, C5) also apply to Holy.

- More mana in long fights: Reverence keeps 50% of the mana regeneration during casts, as the healer talents of the other classes (Reverence, C-H1).
- A capstone that Holy uses: Light's Vigil keeps its live design and costs 50% less mana (Light's Vigil, C-H7).
- The best healer on one tank: Oath of Light gives 30% more healing on its target, in place of flat values (Oath of Light, C-H8).
- Fewer long series with no critical heal (Holy Power, C-H9). Each heal that is not a critical heal increases the critical chance of the next heal.
- A stronger dispel: Cleanse and Purify remove one more effect, in place of a small mana cost decrease (Purifying Power, C-H10).
- A use for Holy Strike and the Seals in a healer build (Sealed Strike, C-H11). Seal of Light gives a party heal, Seal of Wisdom gives mana, and the damage Seals give a Holy hit.

## Holy layout

| Row (points necessary) | Talents | Points in the row |
| --- | --- | --- |
| 1 (0) | Spiritual Focus, Divine Strength | 10 |
| 2 (5) | Healing Light, Reverence (C-H1), Improved Seals, Purifying Power (C-H10) | 12 |
| 3 (10) | Divine Favor, Illumination, Holy Conduit | 8 |
| 4 (15) | Divine Precision, Infusion of Light, Oath of Light (C-H8) | 5 |
| 5 (20) | Consecrated Ground, Holy Shock, Boundless Light, Sealed Strike (C-H11, new) | 7 |
| 6 (25) | Holy Power (C-H9) | 5 |
| 7 (30) | Light's Vigil (C-H7) | 1 |

- Holy has 48 points (live: 46). Sealed Strike (C-H11) adds 2 ranks in row 5, column 4.
- All other talents keep their places and values of the live trees.

## C-H1. Reverence: 25/50% (live: 15/30%)

- **Live text.** "Allows 15/30% of your Mana regeneration to continue while casting." 2 ranks, row 2.
- **Proposed text.** "Allows 25/50% of your Mana regeneration to continue while casting."
- **Problem.** The Paladin has the least mana of the healers. Meditation (Priest), Reflection (Druid) and Mindfulness (Shaman) keep 50%. Reverence keeps 30%.
- **Model.** Meditation, Reflection and Mindfulness: 50% at the last rank.
- **Why this talent.** Holy Power already increases the critical heals, and its real size needs a live test. Reverence has no link to critical heals. It helps most in long fights, and it changes a live talent with no new talent.

**Healing model, against the Druid, 715 healing power, 3 / 5 / 10 min**

| Critical heal | One tank, live | One tank, Reverence 50% | Raid, live | Raid, Reverence 50% |
| --- | --- | --- | --- | --- |
| **175% (main hypothesis)** | **−12% / −10% / −16%** | **−7% / −5% / −8%** | **−43% / −40% / −42%** | **−39% / −35% / −36%** |
| 200% | −7% / −5% / −12% | −2% / +1% / −3% | −40% / −36% / −39% | −36% / −32% / −33% |
| 225% | −2% / −0% / −7% | +3% / +6% / +2% | −36% / −33% / −35% | −32% / −28% / −29% |

The Druid values use the development notes of 2 November 2026 (Bloom, Genesis 10%, no Gift of the Earthmother). All healers use the Forever Spirit regeneration (review of 24 November 2026). See Analysis, Healing.

- **HB2 heals 6–10% more than HB1.** The gain increases with the fight length: +6.5% / +7.6% / +9.9% in raids.
- **At 175% (main hypothesis),** the Druid stays first on one tank, but the gap decreases by 5–8 points. The Druid is then the best healer on one target. This is not the design goal of Holy (W14). Oath of Light (C-H8) gives the first place to the Paladin.
- **At 225%,** Reverence gives the Paladin the first place on one tank in all fight lengths. At 900 healing power, it is +4% / +8% / +4%. The lead stays far below the 20% limit (W14).
- **Raids.** About +4 to +6 points: the Paladin stays 35–39% below the Druid. Light's Vigil (C-H7) gives the raid healing.
- **Only one Holy healing talent.** Before the notes of 2 November 2026, a second healing talent gave a tank lead past the 20% limit. Now it gives 9–14% (see Analysis, Healing, part 7). Reverence 50% is a proposal again since 2 November 2026.

## Effect on Retribution

- **Retribution builds take Reverence 2/2.** RB1 has 7 Holy points in rows 1–2. With 50%, RB1 receives 10.3 mana each sec from Reverence (live: 6.2).
- **The mana lasts 1.6–2.2 min longer** with Blessing of Wisdom. At fresh level 60, plan 1 + 3 lasts 5 min 20 sec (live: 3 min 43 sec).
- **Damage in fights of 5 min (model, Blessing of Wisdom).** Fresh level 60 +2.8%, pre-raid +3.0%, Molten Core +2.1%. Blackwing Lair +0.8%, Naxxramas 0%. Fights of 3 min do not change.
- **wowsims, RB1, item pool set:** no buffs at fresh level 60, +5.3% in 3 min (323 → 340) and +4.8% in 5 min (316 → 331). Full raid buffs: 0% (939 in 2 min, 946 in 5 min). These values use commit dc09e002f0 with the item pool set and the enchants of 28 November. On commit ad6b13af8 with the set of 18 November, it gave +3.9% in 3 min and +4.8% in 5 min. With the preset enchants, it gave +4.0% in 3 min and +4.9% in 5 min. On commit 6084403a9 with the set of 15 November, it gave −0.1% in 3 min and −0.8% in 5 min. On commit 8c7b5a5f5, it gave −0.5% in 3 min and −1.0% in 5 min. With all three judgements ranged, it gave −0.2% in 3 min and −0.8% in 5 min.

  On commit 129fcd89e, it gave +0.1% in 3 min and −0.6% in 5 min. With the set of 12 November (commit 52471a100), it gave +1.0% in 3 min and −0.3% in 5 min. With the set of 11 November, it gave −0.9% in 3 min and −1.6% in 5 min. With the set of 4 November, the gain was +0.4% in 3 min. With the wowsims default set, the gain was +4.2% in 3 min and +5.3% in 5 min.
- **This is accepted.** The gain is only at fresh level 60 without buffs, and it decreases with gear. In a raid, it is 0%. Sacred Arbiter +10% stays the balance lever (W15).

## C-H7. Light's Vigil: 50% mana cost (live: 1,340 mana at rank 3)

- **Live text.** "Applies Light's Vigil to a friendly target for 30 sec. The caster's next Holy Shock on the target incurs no cooldown and heals the target and their party for 326 to 344. Only one Vigil per Paladin may be active in each party." Rank 1: 730 mana, 40 yd range, 1.5 sec cast, 6 sec cooldown. Rank 3 (level 60): 704 to 744 for each party member, 14.3% of healing power, 1,340 mana.
- **Proposed text.** The live text and effect. All ranks cost 50% less mana. The cast time, range, cooldown and heal do not change.

| Rank | Level | Live mana cost | Proposed mana cost |
| --- | --- | --- | --- |
| 1 | 40 | 730 | 365 |
| 2 | 50 | 1,000 | 500 |
| 3 | 60 | 1,340 | 670 |

- **Source of the costs.** Game data of wowsims Forever (25 November and 1 December 2026): spells 1310911, 1311590 and 1311595.
- **Problem.** Rank 3 costs 1,340 mana, 89% of the base mana. It needs two casts (3 sec) for one party heal. With Illumination, it heals 4.2 for each mana point after overhealing (Flash of Light: 5.6). In the model, the Paladin casts it only in fights of 3 min. In raids, the Paladin is 40–43% below the Druid and 18–19% below the Shaman.
- **Model.** Prayer of Healing (Priest) and Chain Heal (Shaman) are group heals with a good value for each mana point. With 670 mana, Light's Vigil has this role.
- **Why this design.** Decision of 2 December 2026: Holy keeps the live design. Light's Vigil is a raid tool. The healer casts it on a party before a damage phase. Sealed Strike (C-H11) with Seal of Light gives a fast and cheap party heal for 5-man groups. Only one value changes, thus the change is simple for the developers.

**How it works**

- Cast Light's Vigil on an ally in the party that has damage (1.5 sec). Then cast Holy Shock on that ally. The Holy Shock has no cooldown, and it heals the target and the party.
- The 6 sec cooldown gives at most one party heal each 6 sec.
- Only one Vigil from each Paladin can be active in a party. Two Paladins can each put one on the same party.
- Spiritual Focus and Illumination name Light's Vigil. They do not change. Illumination returns mana one time for each cast, when one or more of the party heals is a critical heal (W13).

**Healing model, 715 healing power, 3 / 5 / 10 min**

| Critical heal | Case | Live | Light's Vigil 50% cost (C-H7) | C-H7 and Reverence 50% (C-H1) |
| --- | --- | --- | --- | --- |
| **175% (main hypothesis)** | **Raid, against the Druid** | **−43% / −40% / −42%** | **−19% / −15% / −18%** | **−16% / −10% / −12%** |
| 175% | Raid, against the Shaman | −19% / −18% / −19% | +16% / +17% / +15% | +21% / +24% / +22% |
| 175% | One tank, against the Druid | −12% / −10% / −16% | −12% / −10% / −16% | −7% / −5% / −8% |
| 200% | Raid, against the Druid | −40% / −36% / −39% | −14% / −9% / −12% | −11% / −4% / −7% |
| 225% | Raid, against the Druid | −36% / −33% / −35% | −9% / −4% / −7% | −5% / +2% / −1% |
| 225% | Raid, against the Shaman | −9% / −8% / −10% | +30% / +31% / +29% | +36% / +39% / +38% |

- **Raids.** With C-H1 and C-H7 (175%), the Paladin is 10–16% below the Druid. With all Holy proposals, it is −3% / +7% / +9% (see "All Holy proposals together").
- **Why 50%.** At 75% of the cost, the Paladin is 30–33% below the Druid in raids (with C-H1). At 60%, it is 19–22% below. At 50%, it is 10–16% below. At 40%, it is at the Druid level in fights of 5 and 10 min. 50% is a simple value, and the Paladin stays below the Druid in raids.
- **Overhealing.** The model uses 25% overhealing on the party heal, because the Paladin casts it after party damage. With 50% overhealing, the Paladin is 33–35% below the Druid: the party heal then has less value than Flash of Light. The talent gives its value only when the healer casts it at the correct moment.
- **One tank.** No change. The tank receives only a small part of the party heal. The one-tank values come from Reverence 50% (C-H1) and Oath of Light (C-H8).
- **Healing for each mana point.** Light's Vigil and Holy Shock heal about 5,740 (raid, before overhealing) for 626 mana with Illumination. This is 7.0 healing for each mana point after overhealing (live: 4.2, Flash of Light: 5.6).
- **Cast plan.** With C-H1, the Paladin casts Light's Vigil at each cooldown: about 48 casts in 5 min. In fights of 3 min, Flash of Light fills the other global cooldowns.
- **Damage and PvP.** No change. On an enemy, the next Holy Shock also has no cooldown, as in the live version.
- **Earlier values.** On the beta of 18 October, a 50% cost gave too much raid healing. The beta of 30 October has new values, thus 50% is a proposal again.
- **The value depends on the critical heal size.** At 225%, C-H1 and C-H7 give −5% / +2% / −1% against the Druid in raids. The Holy Power test (Open items) gives the real value.

Model: `models/beta-30-oct/light_vigil_ch7.py`.

## C-H8. Oath of Light: 30% (live: +400 / +115 / +229)

- **Live text.** "Swear an Oath to protect target ally for 1 hour, increasing the healing of your Holy Light on them by up to 400, your Flash of Light by up to 115, and your Holy Shock by up to 229. Only one Oath of Light may be sworn by the Paladin at any one time." 1 point, row 4.
- **Proposed text.** "Swear an Oath to protect target ally for 1 hour, increasing the healing of your Holy Light, Flash of Light and Holy Shock on them by 30%. Only one Oath of Light may be sworn by the Paladin at any one time."
- **Duration.** A recent build changes the duration from 5 min to 1 hour (game data of 25 November 2026). The proposal keeps this duration. The healing model does not count the Oath cast, thus no value changes.
- **Problem.** At a 175% critical heal, the Druid is the best healer on one tank. With Reverence 50% (C-H1), the Paladin is 5–8% below the Druid (W14). Also, the flat values give a smaller % with better gear. At 715 healing power, they give Holy Light +19%, Flash of Light +19% and Holy Shock +37%. At 900, they give +18%, +17% and +32%. Forever talents give a % (W27).
- **Model.** Spiritual Healing (Priest) and Purification (Shaman) increase the heals by a %. Oath of Light gives a larger %, on one ally only.
- **Why this talent.** Oath of Light is the single-target talent of Holy. It helps only one ally, thus the raid healing does not change. Light's Vigil (C-H7) stays the raid talent, and Oath of Light becomes the tank talent. A % also gives the same bonus to all ranks of Holy Light (the live text says "up to 400").

**Healing model, one tank, 715 healing power, with Reverence 50% (C-H1) and Light's Vigil 50% cost (C-H7), 3 / 5 / 10 min**

| Critical heal | Oath of Light | Against the Druid | Against the Shaman | Against the Priest |
| --- | --- | --- | --- | --- |
| 175% (main hypothesis) | Live | −7% / −5% / −8% | +16% / +21% / +24% | +16% / +21% / +23% |
| **175% (main hypothesis)** | **30% (C-H8)** | **+2% / +4% / +0%** | **+27% / +33% / +36%** | **+27% / +32% / +35%** |
| 225% | Live | +3% / +6% / +2% | +30% / +35% / +38% | +29% / +34% / +37% |
| 225% | 30% | +13% / +16% / +12% | +42% / +48% / +51% | +42% / +47% / +50% |
| 225% | 20% (the 225% value) | +4% / +7% / +3% | +31% / +36% / +40% | +31% / +36% / +38% |

- **At 175% (main hypothesis),** the Paladin is first or equal on one tank in all fight lengths: 0–4% above the Druid. At 900 healing power, it is +4% / +8% / +5%. This is the design goal of Holy, below the 20% limit (W14).
- **Why 30%.** It is the smallest value of the model that puts the Paladin at or above the Druid in all fight lengths at 175%. 25% gives the Druid level (−2% / +0% / −3%). 35% gives +4% to +8%, and +12% at 900 healing power.
- **The value for 225%.** At 225%, 30% gives 12–16% above the Druid at 715 healing power, and 16–20% at 900. This is at the 20% limit. If the Holy Power test gives 225%, decrease the value to 20%. The tank healing is then near the live value: 3–7% above the Druid (900: 7–11%).
- **Without Reverence 50% (C-H1),** the Paladin is 2–9% below the Druid at 175%.
- **Raids.** No change. The model gives no raid heal to the Oath target.
- **Recovery after a large hit (175%).** With all cooldowns, the Druid is 1–2% above the Paladin (live: 8%). With short cooldowns only, the Paladin is 18% above the Druid after 3 sec (live: 11%). At 225%, 30% gives 18–24% above the Druid with all cooldowns, and 20% gives 9–14%.
- **Maximum.** The raw healing each sec for 30 sec on one tank is 1,493 (live: 1,368, Druid: 1,312).
- **Shaman and Priest.** On one tank, the Paladin is 27–36% above them (live: 16–24%). The Druid is the healer to compare, because it is the best single-target healer of the other classes.
- **PvP.** The Paladin can put the Oath on itself. At 300 to 900 healing power, Holy Shock receives +151 to +237 (live: +256). Thus the instant self-heal decreases. Holy Light receives +603 to +747 (live: +448), and Flash of Light +147 to +233 (live: +129). An enemy can interrupt the 2.5 sec cast of Holy Light.
- **Gear.** The bonus increases with healing power, as the healing talents of the other classes.
- **Healing Light and Oath of Light.** The model multiplies the two % (×1.12 × 1.30). If the game adds them (+42%), the Paladin is −1% / +2% / −2% against the Druid at 175%, and +9% to +13% at 225%. A live test gives the rule (Open items).
- **Builds.** On one tank, HB2 heals 771 / 674 / 594 (live Oath of Light: 704 / 616 / 542). Oath of Light gives 23% of the HB2 healing on one tank (live: 16% of HB1).

Model: `models/beta-30-oct/oath_light_ch8.py`.

## C-H9. Holy Power: a critical chance stack (live: the critical heal bonus only)

- **Live text.** "Increases the critical strike healing bonus of your Holy spells by 10/20/30/40/50%." 5 ranks, row 6.
- **Proposed text.** "Increases the critical strike healing bonus of your Holy spells by 50%. Each time one of your healing spells does not critically strike, the critical strike chance of your next healing spell is increased by 5%. Stacks up to 5 times. Lasts until one of your healing spells critically strikes." Ranks: 10/20/30/40/50% and 1/2/3/4/5%.
- **Problem.** Holy needs critical heals. Illumination returns mana only after a critical heal, and Infusion of Light starts only from one. With low gear, the critical chance is low. At 10%, 59% of the series of 5 heals have no critical heal. The Paladin then has no mana return for a long time. This occurs most below level 60 and at fresh level 60.
- **Model.** The first part is the live talent. The stack part has no model talent in another class. It uses the stack pattern of Vengeance (Retribution): a buff that the results of your own spells build.
- **Why this talent.** Holy Power is the critical heal talent of Holy, and all Holy healers take it. The critical heal stays at 175%. The stacks help most when the critical chance is low, thus the gain decreases with gear.

**Average critical chance with Holy Power 5/5 (C-H9)**

| Critical chance without the stacks | 10% | 15% | 20% | 25% | 30% | 40% |
| --- | --- | --- | --- | --- | --- | --- |
| Average critical chance with the stacks | 21.5% | 25.1% | 28.9% | 32.8% | 36.8% | 45.1% |
| Series of 5 heals with no critical heal (live → C-H9) | 59% → 32% | | 33% → 16% | | 17% → 8% | |

**Healing model, against the Druid, with Reverence 50% (C-H1), Light's Vigil (C-H7) and Oath of Light 30% (C-H8), 175%, 3 / 5 / 10 min**

| Healing power | Holy Power | Raid | One tank |
| --- | --- | --- | --- |
| 715 | Live | −16% / −10% / −12% | +2% / +4% / +0% |
| 715 | 1% for each stack (rank 1) | −13% / −6% / −9% | +4% / +7% / +3% |
| 715 | 3% for each stack (rank 3) | −9% / −1% / −3% | +8% / +11% / +8% |
| **715** | **5% for each stack (C-H9, rank 5)** | **−6% / +3% / +1%** | **+11% / +14% / +11%** |
| 900 | Live | −15% / −10% / −13% | +4% / +8% / +5% |
| 900 | 5% for each stack (C-H9, rank 5) | −5% / +3% / +0% | +14% / +18% / +15% |

- **The model critical chance is 17.8%.** With the stacks, the average is 27.2% (+9.4 points).
- **Raids.** The Paladin goes from 10–12% below the Druid to the Druid level in fights of 5 and 10 min. In fights of 3 min, it stays 6% below.
- **One tank.** The Paladin is 11–14% above the Druid, and 14–18% at 900 healing power. This is below the 20% limit (W14), but near it. Sealed Strike (C-H11) adds to this value: see the part "All Holy proposals together".
- **Smaller values.** 4% for each stack gives −7% / +1% / −1% in raids and +10% / +13% / +9% on one tank. 5% with only 3 stacks gives the same values.
- **Damage.** No change. The stacks count only heals.
- **Limits.** The model adds the average gain to all heals. It does not give the value of fewer long series with no mana return.
- **Risk.** The stacks have no time limit. A Paladin can cast 5 low-rank heals before a pull or a PvP fight, and then start with +25% critical chance. If this is a problem, a 30 sec limit on the stacks removes it.

Model: `models/beta-30-oct/holy_power_ch9.py`.

## C-H10. Purifying Power: one more effect (live: a mana cost decrease)

- **Live text.** "Reduces the mana cost of your Cleanse and Purify spells by 10/20% and reduces the cooldown of your Exorcism and Holy Wrath spells by 17/33%." 2 ranks, row 2.
- **Proposed text.** "Your Cleanse and Purify spells have a 50/100% chance to remove 1 additional effect, and the cooldown of your Exorcism and Holy Wrath spells is reduced by 17/33%."
- **Problem.** Cleanse and Purify cost 8% of the base mana (121 mana at level 60). The live talent saves 24 mana for each cast. This is a small value for 2 points, and it does not make the Paladin a better dispeller.
- **Model.** No model talent in another class yet. The talent keeps its live place, its 2 ranks and its Exorcism and Holy Wrath part.
- **Why this talent.** Purifying Power is the dispel talent of Holy. With 2/2, one cast removes 2 effects. The mana for each removed effect is then 61 (live talent: 97), and the time for each effect is half. The Paladin does not need the mana cost decrease after this change.
- **Not modeled.** The healing model has no dispel. The talent gives no healing value.
- **PvP.** One Cleanse removes 2 effects from an ally. Monitor it against classes with many Magic effects.

## C-H11. Sealed Strike (new): Holy Strike with a Seal

- **Live text.** No talent. Row 5 has three talents. In the live version, Holy Strike can trigger Seal of Light, Seal of Wisdom and Seal of Justice with their usual chance. It does not trigger the damage Seals. Sealed Strike does not change this rule.
- **Proposed text.** New talent, 2 ranks, row 5, column 4: "Your Holy Strike gains an effect from your active Seal: Seal of Light: heals all party members for 50/100% of your Intellect. Seal of Wisdom: restores mana equal to 25/50% of your Intellect. Seal of Righteousness, Command or Fury: deals Holy damage equal to 25/50% of your Intellect."
- **Problem.** A Holy Paladin casts heals, thus it has few weapon attacks. An active Seal gives it almost no value. Holy Strike (20 mana, 10 sec cooldown) has no value for a healer.
- **Model.** Champion of the Light (Retribution) gives spell damage from a % of Intellect. Sealed Strike uses the same stat for a heal, for mana and for damage, thus the values increase with gear.
- **Why this talent.** It gives the healer a choice in melee range, with one button. With Seal of Light, Holy Strike is a small instant party heal. With Seal of Wisdom, it is a mana button. With a damage Seal, it is a small Holy hit.
- **Decision of 2 December 2026: one effect for each Seal, from Intellect.** The talent does not trigger the Seal or the Judgement. Seal of the Crusader and Seal of Justice have no effect. This keeps the balance simple: each effect has one value.

**How it works**

- **Seal of Light.** Each Holy Strike heals the 5 party members for 100% of your Intellect: 438 each at 438 Intellect. One Flash of Light heals about 830 on one target. Thus Holy Strike is the better button when 2 or more party members have damage.
- **Seal of Wisdom.** Each Holy Strike restores 50% of your Intellect: 219 mana at 438 Intellect. With the live Seal effect and Judgement of Wisdom on the target, it is about 290 mana. This is the cost of about 2 casts of Flash of Light, for one global cooldown with no heal.
- **Damage Seals.** Each Holy Strike deals Holy damage equal to 50% of your Intellect: 128 at 255 Intellect (a Retribution character). This is a spell hit. It can miss and it can be a critical hit.
- **The effect does not depend on the weapon or on the Seal rank.** It comes on each Holy Strike that lands, while the Seal is active.
- **Rank 1 Seals.** The Paladin can use rank 1 of a Seal for a lower mana cost, with the full talent effect. Seal of Wisdom rank 1 costs 135 mana (rank 3: 200). For a healer, this gives 0–1 point. The rank 1 Seal effect is also smaller, thus the gain is small.

**Healing model, against the Druid, with C-H1, C-H7 and C-H8, 715 healing power, 438 Intellect, 175%, 3 / 5 / 10 min**

| Holy Strikes that the Paladin uses | Seal | Raid | One tank |
| --- | --- | --- | --- |
| None (no Sealed Strike) | — | −16% / −10% / −12% | +2% / +4% / +0% |
| 30% | Seal of Light | −13% / −7% / −9% | No gain |
| 30% | Seal of Wisdom | −14% / −6% / −8% | +3% / +6% / +3% |
| **50%** | **Seal of Light** | **−11% / −5% / −7%** | No gain |
| **50%** | **Seal of Wisdom** | **−13% / −4% / −6%** | **+4% / +7% / +4%** |
| 100% (maximum) | Seal of Light | −7% / −1% / −3% | No gain |
| 100% (maximum) | Seal of Wisdom | −11% / −1% / +1% | +3% / +9% / +6% |

- **The values use 30–50% of the possible Holy Strikes.** A healer uses Holy Strike only in melee range, when the party has damage or when the mana is low. 100% is the maximum, not a real case.
- **Raids.** Seal of Light gives 3–5 points. Seal of Wisdom gives 2–6 points, most in long fights.
- **One tank.** Seal of Wisdom gives 1–4 points. Seal of Light gives no gain there: the tank receives only 1/5 of the party heal.
- **Fresh level 60 (300 Intellect), 50%.** Seal of Light: −14% / −8% / −11% in raids. Seal of Wisdom: −14% / −6% / −9% in raids and +2% / +5% / +2% on one tank. The talent has a small value with low gear, and no loss.
- **900 healing power and 550 Intellect, 50%.** Seal of Light: −9% / −3% / −5% in raids (without the talent: −15% / −10% / −13%). Seal of Wisdom: +7% / +11% / +10% on one tank (without the talent: +4% / +8% / +5%).
- **Overhealing.** The Seal of Light values use 25% overhealing, because the Paladin uses it after party damage. With 50% overhealing, Seal of Light gives −14% / −8% / −11% at 50%.
- **Other values.** Seal of Light at 125% of Intellect gives −9% / −2% / −5% in raids at 50%: 2 points more than 100%. Seal of Wisdom at 75% of Intellect gives +6% / +11% / +8% on one tank, and at 100%, +9% / +14% / +12%. With all Holy proposals, 75% puts the one-tank lead above the 20% limit. Thus Seal of Wisdom has 50%.
- **Model inputs.** Seal of Wisdom costs 200 mana and Seal of Light 210 mana for 30 sec. The Paladin keeps the Seal active only while it uses Holy Strike. The live Seal of Wisdom effect restores 90 mana (50% chance with a 2.0 speed weapon). Judgement of Wisdom gives 59 mana with a 50% chance. Judgement does not remove the Seal.

**Retribution and Protection (wowsims)**

| Build | Damage each sec | Against the Retribution build |
| --- | --- | --- |
| Retribution, 14/6/31 with Unsealed Wrath | 968 | — |
| 22/0/29, no Sealed Strike | 817 | −16% |
| 22/0/29 with Sealed Strike 2/2 | 841 | −13% |
| 27/0/24 (talent in row 6), no Sealed Strike | 823 | −15% |
| 27/0/24 with Sealed Strike 2/2 | 848 | −12% |
| 24/0/27 with Consecrated Ground 2/2 (Champion of the Light 2/4), no Sealed Strike | 844 | −13% |
| 24/0/27 with Consecrated Ground 2/2 and Sealed Strike 2/2 | 869 | −10% |

- **A Retribution build with Sealed Strike has 10–13% less damage** than the Retribution build. Sealed Strike gives it +3%. But it needs 22 Holy points, thus the build has no Unsealed Wrath (+13%) and no Precision.
- **Consecrated Ground.** It is in Holy row 5, the same row as Sealed Strike. With 2 more Holy points (24/0/27), the build takes it and keeps only 2/4 Champion of the Light. Consecrated Ground gives +5% to this build, and the default rotation casts Consecration. This is the best hybrid build: 869, 10% below Retribution.
- **Row 5 or row 6.** With the talent in row 6 (27 Holy points), the values are almost the same. Row 5 puts it near Holy Shock.
- **Protection** is not in this check. A tank with 22 Holy points has 29 Protection points. It keeps Holy Shield and Reckoning, but it has no Shieldsworn (31 points).
- **Sim.** wowsims Forever commit 9e2e0ef, default Retribution set and rotation, full buffs, one level 63 boss, 3 min, 500 fights. Patch: `models/wowsims-b2/patches/sealed_strike_ch11.patch` (flag `ZZINT=50`).

Model: `models/beta-30-oct/sealed_strike_ch11.py`.

## All Holy proposals together

Holy Power (C-H9) and Sealed Strike (C-H11) both increase the one-tank value. Together with Oath of Light 30% (C-H8), they are near the 20% limit (W14).

**Healing model, against the Druid, all six proposals, Seal of Wisdom on 50% of the Holy Strikes, 175%, 3 / 5 / 10 min**

| Healing power and Intellect | Values | Raid | One tank |
| --- | --- | --- | --- |
| 715 and 438 | As proposed | −3% / +7% / +9% | +14% / +17% / +14% |
| 715 and 438 | Oath of Light 25% | −3% / +7% / +9% | +10% / +12% / +10% |
| 715 and 438 | Seal of Wisdom 75% of Intellect | −0% / +11% / +13% | +17% / +21% / +18% |
| 900 and 550 | As proposed | −0% / +9% / +10% | +18% / +22% / +20% |
| 900 and 550 | Oath of Light 25% | −0% / +9% / +10% | +13% / +17% / +15% |
| 900 and 550 | Oath of Light 20% | −0% / +9% / +10% | +8% / +12% / +10% |
| 900 and 550 | Seal of Wisdom 75% of Intellect | +2% / +14% / +16% | +21% / +27% / +25% |

- **As proposed, the one-tank lead is 14–17% at 715 healing power and 18–22% at 900.** This is below the limit at 715 and at the limit at 900.
- **The lever, if the lead is too large, is Oath of Light (C-H8).** With 25%, the lead is 10–12% at 715 healing power and 13–17% at 900.
- **Raids.** With all six proposals, the Paladin is at the Druid level or above it in fights of 5 and 10 min (+7% / +9%). With Seal of Light in place of Seal of Wisdom, the raid values are −2% / +8% / +5% and the one-tank lead is 5–9%.
- **Decision of 1 December 2026: Oath of Light stays at 30%.** The lead comes in part from Sealed Strike with Seal of Wisdom. This is mana, thus a sustain value in long fights. Sustain is a strength of the Classic Paladin.
- **The real lead can be smaller.** The model uses 50% of the possible Holy Strikes, in melee range. A tank healer often stays at range. W31 monitors the lead.

