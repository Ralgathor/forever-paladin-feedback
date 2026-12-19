# Forever Paladin Talent Proposals

This document gives talent proposals for the WoW Forever Paladin. It has 12 changes and 1 move. The proposals use the live trees of 4 November 2026 and the hotfixes of 4 and 15 December 2026. The live version adopts 8 earlier proposals, and makes 25 others unnecessary. The proposals follow the rules that Forever uses for the other classes. Each proposal uses a talent from another class in the same game build as a model.

**The two main asks**

1. **Redoubt on each Holy Shield cast (C-P1).** Crushing blows go from 10.1% to 1.1% of the boss attacks (wowsims, Warrior 1.0%). With the same consumable rules, the Paladin then takes 15% less damage than the Warrior (live: 5% less).
2. **Oath of Light in raids (C-H12).** Your critical heals on other targets also heal your Oath target for 100% of your Intellect. In raids, Holy goes from 8–11% below the Druid to between 2% below and 2% above (model). The one-tank lead does not change.

**Hotfixes of 4 December 2026.** Righteous Fury now increases all threat by 80%, the value of the alternative C25a. Thus, the live version adopts it. In wowsims master acf2abe6d0 (game build 71309), the live tank has 89% of the Warrior threat (before: 73%) and 86% of the Druid threat (before: 55%). Oath of Light heals about 50% more, and Holy Shock has 20% more base healing. See Beta test results.

**Hotfixes of 15 December 2026.** They went live on 15 December 2026 with hotfix push 115073 (client build 1.60.1.71427), and the game files have all the values of the post. Holy Shock, Oath of Light, Infusion of Light and Illumination heal more or cost less. Light's Vigil costs 20% less mana, a part of Light's Vigil (C-H7). Thus, the live version adopts C-H7 in part. At a 175% critical heal, the live Paladin is 19–25% above the Druid on one tank (before: 3–10% below; this uses the lower ranks with the full Oath of Light bonus) and 8–11% below it in raids (before: 40–43% below). The Warrior receives a new Enrage. Hotfix push 115123 (16 December) gives it +5–25% after a critical hit, and the Warrior gains 0.4% threat on one boss. In wowsims master 23a4e1e23 (18 December, game files of build 71542, pre-raid tank sets of 14 December), the live tank has 90% of the Warrior threat and 80% of the Druid threat (W28). See Beta test results.

**Contents**

- **This tab:** [How to read this document](#how-to-read-this-document) · [Summary](#summary) · [Design rules](#design-rules)
- **Proposals:** [Holy](holy.md) · [Protection](protection.md) · [Retribution](retribution.md) · [Judgements and Blessings](judgements-and-blessings.md)
- **Analysis:** [Analysis](analysis/README.md): [Crushing blows](analysis/crushing-blows.md) · [Threat](analysis/threat.md) · [PvP burst check](analysis/pvp-burst-check.md) · [Mana](analysis/mana.md) · [Healing](analysis/healing.md) · [Damage](analysis/damage.md) · [Builds](analysis/builds.md) · [Tree balance](analysis/tree-balance.md)
- **Tests and open items:** [Beta test results](beta-test-results.md) · [Open items](open-items.md) · [Withdrawn ideas](withdrawn-ideas.md) · [Sources](sources.md)

## How to read this document

- **C2 to C5 (spell change).** These change baseline spells, not talents. Shoulder the Burden (C-P5) is also a new baseline spell.
- **C-H, C-P and C-R (talent change).** These change what a talent does, add a talent or remove a talent. The letter after C gives the tree: H (Holy), P (Protection), R (Retribution). A change can also move the talent. The text then gives the new row.
- **M-H, M-P and M-R (move).** These move a talent to a different row. The talent text does not change. Stoicism (M-P2) is the only open move.
- **New IDs.** A new proposal takes the next free number of its series. A new proposal never takes the number of a withdrawn proposal.
- **Names.** The text gives the name first and the ID in parentheses, for example Sanctified Judgement (C-R3).
- **C2a** is the alternative to Personal Judgement of the Crusader (C2). **C-P11a** is the alternative to the Lay on Hands part of Devoted Sacrifice (C-P11).
- **Withdrawn ideas** have no ID. They are in the [Withdrawn ideas](withdrawn-ideas.md) tab only. A withdrawn proposal shows its earlier ID there, because the Analysis tabs still use it.
- **Data.** Forever client build 1.60.1.70755, hotfix push 113578 (live version of 4 November 2026, launch), from the game files in wowsims Forever. The hotfixes of 4 and 7 December 2026 come from the Blizzard post of 4 December (Sources). Since 5 December, wowsims master acf2abe6d0 has the game data of build 71309 with these hotfixes. The doc uses its exact values. The hotfixes of 15 December 2026 come from the Blizzard post of 12 December (Sources). They went live with hotfix push 115073 (client build 1.60.1.71427), and wowsims master 484de468f reads their game files. Player tests from 19 October 2026 and later. The text tells you when a value comes from an in-game tooltip. The live trees are the trees of the beta of 30 October 2026 (hotfix push 113554). The names b2 and beta-30-oct refer to these trees.
- **Analysis values.** The Analysis tabs use the live trees. Beta test results gives the first model results for the live trees. A proposal says when its values must be modeled again.
- **Limits.** These are design proposals. No player has tested them in the game. The combat and mana values use Classic 1.12 rules when no test gives a different rule. Each estimate gives its assumptions.
- **Calculator.** You can try all proposals in the talent calculator. Use the Live/Proposed button to compare.

## Summary

**Changes**

| ID | Talent | Tree and row | Live | Proposed |
| --- | --- | --- | --- | --- |
| C2 | Judgement of the Crusader | Baseline spell | Uses the one Judgement of the Paladin | Personal debuff. It does not count against the one-Judgement limit |
| C4 | Hand of Sacrifice | Baseline spell | Blessing of Sacrifice: 55 damage for each hit moves to you. No cooldown | Up to 825 damage moves to you. Lasts 30 sec, 15 sec cooldown |
| C5 | Hands: Sacrifice, Protection and Freedom | Baseline spells | Blessings of Sacrifice, Protection and Freedom use a Blessing slot | The spells take the name Hand of. No Blessing slot. One Hand from each Paladin on a target |
| C-H10 | Purifying Power | Holy, row 2 | Cleanse and Purify cost 10/20% less. Exorcism and Holy Wrath cooldown −17/33% | Cleanse and Purify have a 50/100% chance to remove 1 more effect. Exorcism and Holy Wrath cooldown −17/33% |
| C-H12 | Oath of Light | Holy, row 4 | Holy Light +600, Flash of Light +350, Holy Shock +600 on one ally | The same. Your critical heals on other targets also heal the Oath target for 100% of your Intellect |
| C-P1 | Redoubt | Protection, row 1 | 10% chance on each melee attack against you: +6–30% block | The same. Each Holy Shield cast also starts it |
| C-P5 | Shoulder the Burden (new) | Baseline spell | — | 50% of the threat of an ally moves to you, 5 min cooldown |
| C-P7 | Reach of Law (new) | Protection, row 5 | — | 2 ranks, requires Swift Judgement: Judgement and Swift Judgement range +5/10 yards while Seal of Fury is active |
| M-P2 | Stoicism | Protection | Row 5, column 1 | Row 4, column 4 (move only, for Reach of Law) |
| C-P11 | Devoted Sacrifice (new) | Protection, row 3 | — | 2 ranks: Lay on Hands drains only 75/50% of your current mana, and you take 20/40% less damage from your Hand of Sacrifice. Alternative C-P11a: the spell drains 50% for all Paladins |
| C-P13 | Toughness | Protection, row 3 | +2–10% armor from items | Removed. Devoted Sacrifice (C-P11) takes its place |
| C-P14 | Swift Judgement | Protection, row 4 | Requires Templar's Bulwark | No prerequisite |
| C-R3 | Sanctified Judgement | Retribution, row 2 | 33/66/100% chance to return 20/40/60% of the Seal cost | 100% chance at all ranks. The return is 20/40/60% of the Seal cost |

**Adopted in the live version**

| ID | Proposal | What the live version does |
| --- | --- | --- |
| C25a | Righteous Fury: all threat +80% | Hotfixes of 4 December 2026: Righteous Fury increases all threat by 80% (was 33%). Holy threat keeps its additional 90% |
| C3 | Blessing of Light: removed | Blessing of Light and Greater Blessing of Light are removed. Oath of Light (new Holy talent) gives their bonus on one ally |
| C-H7 (in part) | Light's Vigil: a lower mana cost | Hotfixes of 15 December 2026: all ranks of Light's Vigil cost 20% less mana (rank 3: 1,070, was 1,340). The proposal asked for 50% less |
| C-H1 (move) | Reverence to Holy row 2 | Reverence is in row 2. Its values are 15/30% |
| C-P5 (removal) | Improved Seal of Fury: removed | Improved Seal of Fury is removed |
| C-R1 | Conviction: attacks and spells | Conviction gives 2/4/6% critical chance with all spells and attacks |
| M-H5 | Divine Precision: row 4, no requirement | Divine Precision is in row 4 with no requirement |
| M-R1 | Two-Handed Weapon Specialization: row 4 | Two-Handed Weapon Specialization is in row 4 |

## Design rules

Forever uses five rules for its talent trees. All proposals follow these rules.

1. **No talents that improve a buff.** Buffs such as Blessing of Kings come from the trainer.
2. **Rows 1 and 2 are for all specs.** The first talents must give the other two specs a reason to put points in the tree.
3. **Shared stats are for melee and spells.** Precision gives hit for both. Thundering Strikes (Shaman) gives critical hit for both.
4. **Each tree has 1-point signature talents** in rows 3 and 4. Each tree ends with a 1-point talent at 30 points.
5. **The class identity stays.** Holy heals with the Light and is the best single-target healer. It does not need to be the best raid healer. Protection holds the enemy with a shield. Retribution judges with a two-handed weapon and Seals.

### Forever design orientation (development notes of 3 November 2026)

Blizzard gave its class design direction in the development notes of 3 November 2026 (see Sources). The proposals follow it.

- **Headroom.** Blizzard no longer holds each class to a Classic power budget. It raised the damage of most classes and the health of high-level creatures. The comparisons use the Forever values, never Classic budgets.
- **Balance goal.** The aim is "not perfect numerical equality", but "every class valuable to the groups they join". Forever doubles down on the differences between classes rather than unifying them. Each proposal argues from the Paladin identity, not from parity with another class. A model talent from another class justifies the mechanic, not an equal value.
- **Later expansions.** Blizzard was "hasty in turning to Burning Crusade- or Wrath-era solutions" and wants designs "that better fit into the Forever combat model". The proposals use no idea from a later expansion.
- **Tuning freeze.** Except bugs and serious outliers, Blizzard plans no big tuning change until the raids open in December 2026. A large tuning pass follows, from player data. The proposals are input for that pass. The tank threat gap (W28) was a serious outlier: Blizzard removed Blessing of Salvation, gave the Druid Bear Form +115% and gave the Paladin no compensation. The hotfixes of 4 December 2026 give Righteous Fury +80% (C25a).
- **Tank parity.** Righteous Fury is trainable at level 10 "to mirror the level that other Tanks gain access to their tanking stance". Righteous Fury is the Paladin stance. The hotfixes of 4 December 2026 give it +80%, the value of Defensive Stance.

### What the other classes have

| Pattern | Other classes | Paladin, live |
| --- | --- | --- |
| Mana regeneration during casts (healers) | Meditation (Priest), Reflection (Druid), Mindfulness (Shaman): 50% | Reverence: 30%. Illumination returns 70% of the base mana cost since 15 December 2026 |
| Mana regeneration during casts (damage and hybrid specs) | 50% at about 20 points: Bestial Discipline, Resourcefulness (Hunter), Improved Stormstrike (Shaman), Spirit Tap (Priest) | None for Protection or Retribution |
| Healing bonus deep in the tree | Spiritual Healing (Priest, 25 points), Purification (Shaman, 25 points) | Healing Light (+12%) at 5 points. Oath of Light (flat bonus, one ally, +50% on 4 December 2026, Flash of Light and Holy Shock +100% and +74% on 15 December) at 15 points |
| Shared critical hit | Thundering Strikes (Shaman, row 1): all spells and attacks | Conviction (row 2): all spells and attacks |
| Two-handed weapon talent | Warrior: 15 points | 15 points |
| Stun cooldown talent | Brutal Impact (Druid): 2 ranks, −15/−30 sec on Bash | Improved Hammer of Justice: 3 ranks, −5/−10/−15 sec |
| Area taunt | Challenging Shout (Warrior), Challenging Roar (Druid): 10 yards, 6 sec, 10 min | None |
