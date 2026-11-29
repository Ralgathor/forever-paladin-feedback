# Protection

The live version changes most of the Protection tree. Righteous Fury now increases all threat by 33%. Shieldsworn gives a Holy Strike each 6 sec that triggers Holy Shield and Shield Specialization. Thus, mana is no longer a main problem (see Beta test results). But the development notes of 2 November give the Warrior and the Druid about 44% more threat, and the Paladin no change. The Protection proposals now give:

- The Warrior threat again, with a larger Righteous Fury bonus (C25, a baseline spell).
- A fix for crushing blows (Redoubt, C-P1). This is the largest difference between the Paladin and the Warrior.
- A threat transfer for tank swaps and groups (Shoulder the Burden, C-P5, a baseline spell).
- A ranged pull for dungeons: a longer Judgement range with Seal of Fury (Reach of Law, C-P7).
- A Lay on Hands that does not drain all the mana, and a Hand of Sacrifice that costs less health (Devoted Sacrifice, C-P11).
- No talent that gives only armor (Toughness removal, C-P13). Devoted Sacrifice takes its place.
- No prerequisite for Swift Judgement (C-P14). Templar's Bulwark and Swift Judgement have different uses.

## Protection layout

| Row (points necessary) | Talents | Points in the row |
| --- | --- | --- |
| 1 (0) | Divine Intellect, Redoubt (C-P1) | 10 |
| 2 (5) | Precision, Guardian's Favor, Sacred Duty | 7 |
| 3 (10) | Templar's Bulwark, Improved Hammer of Justice, Shield Specialization, Devoted Sacrifice (C-P11) | 8 |
| 4 (15) | Swift Judgement (C-P14), Improved Righteous Fury, Anticipation, Stoicism (M-P2) | 11 |
| 5 (20) | Reach of Law (C-P7), Holy Shield, Reckoning | 8 |
| 6 (25) | Iron Creed | 3 |
| 7 (30) | Shieldsworn | 1 |

- Protection has 48 points (live: 49). The Warrior Protection tree has 50.
- Toughness removal (C-P13) deletes Toughness (row 3, column 4). Devoted Sacrifice (C-P11) takes its place. All other talents, except Stoicism (M-P2), keep their places in the live trees. Row 5, column 4 stays free.
- Row 2, column 3 is not free. The arrow from Redoubt to Shield Specialization passes through it.

## C-P1. Redoubt: Holy Shield also starts it

- **Proposed text.** "Damaging melee attacks against you have a 10% chance to increase your chance to block by 6/12/18/24/30%. Lasts 10 sec or 5 blocks. Casting Holy Shield also triggers this effect."
- **Change.** Only the Holy Shield trigger is new. If Redoubt is active, a new trigger sets it again to 10 sec and 5 blocks.
- **Why.** It removes most crushing blows (see Analysis, Crushing blows).
- **Live.** The live version gives Redoubt 6–30% again (beta of 18 October: 4–20%). Holy Shield is now in row 5.
- **Value (wowsims, live version).** With Holy Shield (30%) and Redoubt 5/5 (30%), block from talents can be 60%. This removes almost all crushing blows: 10.2% → 1.1% of the boss attacks. The Warrior has 1.0%. Thus, 60% is not too much. Keep 6–30% (see Protection, wowsims check).
- **Other specs.** Holy and Retribution can take Holy Shield with 20 Protection points. Then their Redoubt also starts with each Holy Shield.

## C-P5. Shoulder the Burden (baseline spell)

- **Proposed text.** "You shoulder the burden of a friendly party or raid member, transferring 50% of their threat against all enemies to you." Instant, 30 yards, 5 min cooldown, 45 mana (3% of base mana). All Paladins can learn it.
- **Problem.** The Paladin tank has no area taunt and no threat transfer. Judgement of Fury taunts only one enemy, at 10 yards. Thus, tank swaps and threat on a group of enemies are difficult. The live version gives more threat, but no new tool for a swap.
- **Change.** Shoulder the Burden moves half of the threat of the ally to the Paladin, on each enemy. The ally keeps the other half. Thus, the ally must still control their threat.
- **Model.** Fade (Priest) and Feint (Rogue) decrease the threat of a player. Shoulder the Burden also moves that threat to the tank.
- **Raw threat.** The threat that moves does not change. Righteous Fury does not multiply it.
- **Tank swaps.** First use Judgement of Fury to take the boss. Then use Shoulder the Burden on the other tank. You then have 1.5 times their threat, and they keep 0.5 times. Do not use it before the taunt: the threat of the other tank decreases, and a damage dealer can then pull the boss.
- **PvP.** Players do not use threat. Thus, the spell has no effect in PvP.
- **Why a baseline spell.** The live version gives the Protection tree its ability talents: Templar's Bulwark, Swift Judgement, Holy Shield and Shieldsworn. There is no place for one more ability talent.
- **Why 5 min.** It works on all enemies that the ally has threat on, at any range, and the threat stays moved. Thus, it is near an area taunt. Challenging Shout (Warrior) and Challenging Roar (Druid) have 10 min, but they taunt all enemies. Mocking Blow (Warrior) has 2 min, but it works on one target for 6 sec. Most boss fights last 3–6 min. At 5 min, a raid tank uses it one time for each tank swap.
- **Sacred Duty.** Sacred Duty does not decrease the cooldown of Shoulder the Burden. The 5 min cooldown is the final value.
- **Other specs.** Holy and Retribution also have the spell. The threat goes to the caster, not to a tank. Thus, a Holy or Retribution Paladin only takes the boss with it. The risk is low.
- **No change.** Righteous Fury, Seal of Fury and its absorb shield stay baseline spells. Righteous Fury (C25) changes only the threat value.

## C-P7. Reach of Law (new talent): row 5, column 1

- **Proposed text.** "Increases the range of your Judgement and Swift Judgement by 5/10 yards while Seal of Fury is active." 2 ranks. Requires Swift Judgement.
- **Position.** Row 5, column 1, below Swift Judgement. Stoicism moves to row 4, column 4 (Stoicism move, M-P2).
- **Problem.** In dungeons, the tank must pull enemies from a distance. Judgement of Fury taunts one enemy, but only at 10 yards. The Warrior has Charge in Defensive Stance, and the Druid has Feral Charge. The Paladin has no ranged pull.
- **Change.** With Reach of Law 2/2, the range is 20 yards (15 yards at 1/2). Swift Judgement gives a second Judgement each min. Thus, the tank has two ranged pulls.
- **Seal of Fury only.** Seal of Fury is the tank Seal. Retribution PvP builds also take Swift Judgement, but with Seal of Command or Seal of Justice. Thus, the range of their Judgements does not change.
- **Model.** Arctic Reach (Mage) and Nature's Reach (Druid) give +10/20% range in 2 ranks. Hawk Eye (Hunter) gives +2/4/6 yards. Reach of Law gives yards: the range of Judgement is short (10 yards), thus a % gives an unclear value.
- **Cost.** A dungeon tank takes it for 2 Benediction points: [`v6p-353011021350153102-52233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-353011021350153102-52233). In wowsims, the threat does not change against PT1 (1,214 each sec), because the raid buffs fill the mana. A raid tank can skip it.
- **Not in the sim.** wowsims does not model the pull. The value is the range, not damage or threat.

## M-P2. Stoicism move: row 4, column 4

- **Change.** Stoicism moves from row 5, column 1 to row 4, column 4. The ranks and the text do not change.
- **Why.** Reach of Law (C-P7) takes the place below Swift Judgement, for the prerequisite arrow. Row 4, column 4 is free.
- **Effect.** Stoicism opens at 15 Protection points (was 20). A PvP build receives the stun resistance for 5 fewer points.

## C-P11. Devoted Sacrifice (new talent): row 3, column 4

- **Proposed text.** "Your Lay on Hands drains only 75/50% of your remaining Mana, and reduces the damage you take from your Hand of Sacrifice by 20/40%." 2 ranks.
- **Position.** Row 3, column 4, the place of Toughness (Toughness removal, C-P13).
- **Theme.** The Paladin gives its own resources to save others. Lay on Hands costs mana, and Hand of Sacrifice costs health. Devoted Sacrifice makes the two spells cost less.
- **Lay on Hands.** The spell keeps its heal, its 20 min cooldown and its mana for the target.
- **Problem.** Lay on Hands drains all the mana of the Paladin (Forever spellbook, all ranks). Forever decreases the cooldown from 1 hour to 20 min. Thus, the Paladin can use it about one time for each boss. But the drain is largest when the mana is full, early in a fight. Thus, Paladins use it only when their mana is already low.
- **Keep mana for the role.** With Devoted Sacrifice (C-P11), the Paladin can use Lay on Hands at any time and always keeps half of the mana. The healer continues to heal, the tank keeps its threat, and Retribution keeps its damage. The time until the mana is back is also half (see the table).
- **Other saves.** At 0 mana, the Paladin cannot cast Divine Shield (110 mana), Hand of Protection (7% of base mana) or Hammer of Justice (100 mana). With Devoted Sacrifice (C-P11), these saves stay available.
- **Hand of Sacrifice.** The pool does not change. The target is still protected from up to 825 damage (Hand of Sacrifice, C4). Only the damage that the Paladin takes decreases: about 660 at 1/2 and 495 at 2/2. A tank takes the damage of an ally in addition to the boss damage. Thus, without Devoted Sacrifice (C-P11), a tank uses Hand of Sacrifice only when its health is high.
- **Why 20/40%.** At rank 1, the drain is 75%. Lay on Hands is then more efficient than the usual heals only below 21% mana. Thus, the Hand of Sacrifice part gives the value of rank 1. At 40%, the Paladin still takes more than half of the damage. With Hand of Sacrifice each 15 sec (C4), 2/2 removes about 22 damage per sec from the raid.
- **Model.** Improved Health Funnel (Warlock) and Improved Mend Pet (Hunter) are 2-rank talents for save spells. Sacred Duty also gives two effects in one talent.
- **Cost for Holy.** Holy takes it with 12 Protection points, for example Divine Intellect 5, Guardian's Favor 2, Sacred Duty 2, Precision 1 and Devoted Sacrifice 2. Holy keeps 39 points. Holy then removes only damage talents: Improved Seals and Consecrated Ground. In row 4, the cost was 17 points.
- **PvP.** Divine Shield already stops all the damage that moves (W20). Thus, the Hand of Sacrifice part does not change the Divine Shield risk.
- **Design rule 1.** Lay on Hands and Hand of Sacrifice are not buffs (Hands, C5). Thus, Devoted Sacrifice (C-P11) does not break the rule.

**Cast at full mana**

| Spec (maximum mana, mana income) | Heal (maximum health, estimate) | Live: time until the mana is back | Devoted Sacrifice (C-P11) 2/2: drain, time until the mana is back |
| --- | --- | --- | --- |
| Holy (4,416, +22.6 per sec) | About 4,000 | 3 min 15 sec | 2,208: 1 min 38 sec |
| Protection, fresh level 60 (2,897, +14.5 per sec while it tanks) | About 5,500 | 3 min 19 sec | 1,449: 1 min 39 sec |
| Protection, Naxxramas (4,900, +36.9 per sec while it tanks) | About 8,500 | 2 min 12 sec | 2,450: 1 min 6 sec |

- The Holy values use a fresh level 60 Holy profile with no raid buffs and no consumables: 4,416 mana and 22.6 mana per sec.
- The Protection values use the tank of the live version with Blessing of Wisdom and no Consecration (see Beta test results).

**Why 50%**

At 900 healing power and 19% critical heals, Flash of Light and Holy Light give about 5.75 healing for each mana point. This value has no Blessing of Light. Thus, 4,000 healing costs about 695 mana. If the drain is less than 695 mana, Lay on Hands is more efficient than the usual heals.

| Drain (% of the current mana) | Drain at full mana (Holy) | More efficient than the usual heals below | Mana that stays after a cast at 30% mana |
| --- | --- | --- | --- |
| 25% | 1,104 | 63% mana | 994 |
| 40% | 1,766 | 39% mana | 795 |
| 50% (Devoted Sacrifice, C-P11, rank 2) | 2,208 | 31% mana | 662 |
| 75% (Devoted Sacrifice, C-P11, rank 1) | 3,312 | 21% mana | 331 |
| 100% (live) | 4,416 | 16% mana | 0 |

- Below 50%, a healer can use Lay on Hands for mana at half mana. Then it is not an emergency heal.
- Above 60%, the drain is almost the same as the live version.
- With better gear, the healing for each mana point increases more than the health. Thus, 50% becomes safer in late raids.

**Mana for the target**

- Rank 3 restores 550 mana to the target. The drain occurs first.
- If the Paladin casts it on itself, the Paladin receives more mana than it loses below 1,100 mana (live: below 550). The maximum is +550 in the two cases, at 0 mana.
- This is about one time for each boss: about 5% of the mana of a Holy Paladin in a 5 min fight. A Major Mana Potion gives 1,350–2,250 each 2 min. See W18.

**Alternative to the Lay on Hands part**

| ID | Option | How it works | Precedent | Tradeoff |
| --- | --- | --- | --- | --- |
| C-P11a | Change the base spell (use this if Blizzard does not want the talent) | Lay on Hands drains 50% of the current mana for all Paladins. Devoted Sacrifice keeps only the Hand of Sacrifice part | Forever moves the cooldown of Improved Lay on Hands into the spell | All specs receive it with no points. There is no talent choice. Retribution raid builds also receive it |

## C-P13. Toughness removal

- **Change.** Remove Toughness (row 3, column 4, 5 ranks: +2–10% armor from items). Devoted Sacrifice (C-P11) takes its place.
- **Why.** Toughness gives only a stat. The Protection Warrior of Forever has no armor talent.
- **Balance with Redoubt (C-P1).** With the item pool threat sets, the full threat consumables and the enchants, the live Paladin takes 5% less damage than the Warrior. With Redoubt (C-P1), it takes 15% less, and 13% less without Toughness (see the table). With the item pool survival sets, the live Paladin takes 11% less damage than the Warrior, Redoubt 17% less, and 15% less without Toughness. The TMI is a little higher than the Warrior TMI: 31.6 against 30 with the threat sets, and 25.3 against 23 with the survival sets (Analysis, Threat, part 6). Before 18 November evening, the Paladin had no enchants, and only the Druid had Greater Stoneshield Potion in the survival sets. Redoubt then gave 2% more damage taken than the Warrior with the survival sets.
- **Druid.** Thick Hide (Druid) gives armor. But the Druid tank cannot block, and armor is its main defense.
- **Holy and Retribution.** These specs do not take Toughness. Thus, they lose nothing. Holy can now take Devoted Sacrifice (C-P11) with 12 Protection points.
- **Tank points.** Toughness removal frees 5 points. The tank uses them in the other trees, for example Retribution.

**wowsims, item pool tank sets, full threat consumables, enchants, 3 min, 3,000 iterations, TMI with a 6 sec window (a lower TMI is better)**

| Case | Damage taken each sec | TMI |
| --- | --- | --- |
| Paladin, live | 282 | 37.5 |
| Paladin, live, no Toughness | 288 (+2%) | 38.4 (+2.5%) |
| Paladin, Redoubt (C-P1) | 253 | 30.8 |
| Paladin, C-P1 and C-P13 | 258 (+2%) | 31.6 (+2.5%) |
| Warrior | 298 | 30 |

- Threat does not change: 1,502 each sec with C-P1, with and without Toughness.
- Without Paladin consumables (the runs before 4 November evening): live 384 (TMI 68.6), C-P1 339 (55.3), C-P1 and C-P13 346 (56.7), Warrior 300 (41).

## C-P14. Swift Judgement: no prerequisite

- **Change.** Swift Judgement (row 4, column 1) no longer requires Templar's Bulwark (row 3, column 1). The text and the place do not change.
- **Why.** The two talents have different uses. Templar's Bulwark is a defensive cooldown. Swift Judgement is a second Judgement for pulls and for the PvP stun burst. The arrow makes a build put a point in a talent that it does not use.
- **Who gains.** Retribution PvP builds take Swift Judgement for the burst, and now keep 1 point. A build with Reach of Law (C-P7) needs only Swift Judgement.
- **Tanks.** The tank builds keep Templar's Bulwark for the absorb shield. Thus, they do not change.

## C25. Righteous Fury: +90% to all threat (baseline spell)

- **Proposed text.** "Increases all threat generated by 90%, and all threat generated by your Holy attacks by an additional 90%. Lasts 30 min." Live: 33%, and an additional 90%.
- **Change.** Only the first part changes: all threat ×1.33 → ×1.9. Holy threat is then ×3.61 (live: ×2.527). The damage reduction and Improved Righteous Fury do not change.
- **Problem.** The development notes of 2 November give Defensive Stance +80% threat (was +30%) and Bear Form +115% (was +50%). The Paladin has no change. Thus, the live Paladin tank has 76% of the Warrior threat in wowsims (see Analysis, Threat). These values use wowsims master a0c26b1758 (29 November). The tanks have the item pool sets of 29 November, and the enchants and set bonuses of 28 November, and the full threat consumables with one elixir for each group (the same rules for the three tanks). The Paladin sets have Crusader in place of Revelation: no Protection ability procs Revelation in the game.
- **Why +90%.** It gives the Paladin ×1.43 (1.9 ÷ 1.33). The notes give the Warrior ×1.445 and the Druid ×1.433. Thus, the Paladin has the same change as the other tanks. In wowsims, the Paladin with C25 has 108% of the Warrior threat, and 111% with Redoubt (C-P1). Thus, C25 closes the gap. To reach the Warrior with Redoubt, Righteous Fury needs about +70% (28 November: +71%; 18 November: +73%; without the enchants: +77%). The value stays +90% until the next review of the numbers.
- **Blessing of Salvation.** The notes give the Bear Form raise as compensation for the removal of Blessing of Salvation. Salvation decreased the threat of the damage dealers by 30%. Thus, a tank needs ×1.43 (1 ÷ 0.7) to keep the same lead. The Warrior and the Druid received this value. The Paladin received +33% in the beta of 30 October, before the notes. Before the notes, the Paladin needed this +33% to reach the Warrior.
- **Righteous Fury in the game files.** Spell 25780 has two threat effects: +90% for Holy damage and +33% for all damage. wowsims multiplies the two effects: Holy damage has ×2.53. C25 changes only the +33% effect. The +90% Holy effect does not change.
- **Bonus threat of the abilities.** In wowsims, Revenge, Heroic Strike and Shield Slam give 29% of the Warrior threat as bonus threat. Maul, Primal Bite and Lacerate give 53% of the Druid threat. The Paladin has 6%: Holy Strike with Iron Creed and Holy Shield. The stance and form raise multiplies this bonus threat too. Without the spell power consumables of the Paladin (consumables of 16 November), C25 alone gave only 91% of the Warrior.
- **Tuning pass.** The developers expect a large tuning pass before the raids. If this pass changes the Warrior or Druid threat, review C25 again.
- **The Druid of 12 November.** wowsims master 52471a100 gives Lacerate 10/3 threat for each point of damage: Druid +43%. wowsims measured this rule only on rank 2, at levels 38 to 50. Against this Druid, the Paladin with C25 has 77%, and 79% with Redoubt. A level 60 test must confirm the rule before a change to C25 (W28).
- **Model.** On 2 November, Defensive Stance (Warrior) and Bear Form (Druid) received a larger flat threat bonus. Righteous Fury is the tank state of the Paladin. C25 gives it the same type of change.
- **Why a baseline spell.** The notes changed the stance and the form, not talents. Thus, the design rules for talents do not apply.

**wowsims, 3 min, item pool tank sets, full threat consumables, enchants, full buffs, one level 63 boss** (as Analysis, Threat, part 6)

| Case | Threat each sec | % of the Warrior | % of the Druid |
| --- | --- | --- | --- |
| Warrior | 1,921 | 100% | 71% |
| Druid | 2,699 | 141% | 100% |
| Paladin, live | 1,453 | 76% | 54% |
| **Paladin, Righteous Fury (C25)** | **2,070** | **108%** | **77%** |
| Paladin, C25 and Redoubt (C-P1) | 2,140 | 111% | 79% |
| Paladin, C25a (+80%) | 1,962 | 102% | 73% |
| Paladin, C25a and Redoubt (C-P1) | 2,028 | 106% | 75% |

The Warrior and Druid values are native values of wowsims. All values come from master a0c26b1758 (29 November), with Judgement of Fury as a ranged attack (hotfixes of 11 November). The sets are the item pool sets of 29 November. The Warrior set has three pieces of Battlegear of Glory, Sabatons of Glory, Breastplate of Heroism, Ironfoe and Intricately Runed Shield. The Paladin set has four pieces of Justice Battleplate, Soulforge Chestguards, Bracers of Valor, Draconian Deflector, The Lion Horn of Stormwind and Blackhand's Breadth, with Crusader on the weapon and Libram of Invocation. The Druid set has four Grovekeeper pieces (Grovekeeper Rage) and two Feralheart items.

The Druid has Bear Form +115% and the Maul, Swipe and Primal Bite threat of the player data. Commit 3633d376a gives Shield Slam flat threat: the Warrior gains 5%. Commit 52471a100 gives Lacerate 10/3 threat: the Druid gains 43%. Commit 129fcd89e decreases the Hand of Justice and Ironfoe procs: the Warrior loses 3% and the Druid 1%. On commit 8c7b5a5f5, the new Warrior set had 5% less threat and took 9% less damage. On commit 6084403a9, new rage rules give the Warrior +3% and the Druid +7% with the same sets. The new Warrior set of 15 November then gives the Warrior 7% more threat. On 16 November, an open search of all slots gives the Warrior set 9.6% more threat, and the Paladin set 2.5% more. On 17 November, the full threat consumables give the Paladin 18% more threat, the Warrior 3% and the Druid 6%. On 18 November, master ad6b13af8 gives the Warrior 1% more threat from a new rage rule. The new Druid set has 1% less threat and takes 4% less damage. On 18 November evening, the same enchant rules apply to the three tanks: the Paladin gains 6% threat, the Druid 4% and the Warrior 1%. On 19 November, Crusader replaces Revelation on the Paladin weapon: −2% threat. On 27 and 28 November, master dc09e002f0 and new item, enchant and set searches give the Paladin 2% more threat, the Warrior 1% and the Druid 1%. The crafted class sets of Forever (Justice Battleplate, Battlegear of Glory, Grovekeeper Rage) are now in the sets. On 29 November, master a0c26b1758 gives the Warrior 1.6% less threat, and the Druid does not change. The new Paladin set has the same threat and takes 1% less damage. The Paladin consumables of 4 to 16 November had no flask, no spell power food and no Elixir of Holy Power. Flask of Supreme Power alone gives the Paladin +10%.

- **Gear levels (model).** With C25, the live Paladin has 117% of the Warrior threat at fresh level 60 and 101% in Naxxramas. Before the notes, it had 118% and 101%. With C25a, it has 111% and 96%.
- **All threat cases.** Analysis, Threat, part 9 gives parts 1 to 8 again with C25 and C25a.
- **Pull.** With a Fury opener, the Paladin has 145% of the Warrior threat after 3 sec and 116% after 10 sec. In its best short windows, it has 92–102% of the Warrior (live: 63–72%).
- **Groups.** On 3 enemies, the Paladin total is 3,069 threat each sec. The Warrior has 2,584 and the Druid 2,793. On the enemy with the least threat, the Paladin has 3.1 times the Warrior threat.
- **Other specs.** Holy and Retribution use Righteous Fury only to tank. In PvP, threat has no effect.
- **Alternative C25a.** +80% to all threat, the value of Defensive Stance. The live tank then has 102% of the Warrior threat in wowsims, and 106% with Redoubt (C-P1). The model gives 95% (Analysis, Threat, part 9). On 28 November, C25a gave 102% and 105%. On 18 November, C25a gave 101% and 104%. With Revelation on the weapon, C25a gave 103% and 106%. Without the enchants, it gave 98% and 101%, and with the consumables of 16 November 87% and 90%. The model needs C25 in the late raids.
- **First, a live test.** The hotfixes of 4 November have the Warrior and Druid values of the notes. The live realms must confirm them before this change (W28).

## wowsims check

- **Sim.** wowsims Forever, master commit a0c26b1758 (Holy Shield rank 4, ranged Judgement of Fury), with the proposals as flags (models/wowsims-b2). The item pool Protection set of 29 November, with four pieces of Justice Battleplate, Soulforge Chestguards, Bracers of Valor and Draconian Deflector (Analysis, Threat, part 6). Enchants of 28 November, with Crusader on the weapon (Analysis, Threat, part 6), default rotation, talents 12/32/7 with Redoubt 5/5. Full threat consumables with one elixir for each group, for example Flask of Supreme Power and Elixir of Holy Power (Analysis, Threat, part 6). A level 63 boss attacks the Paladin from the front. Full buffs, 3,000 iterations, 3 min, as in Analysis, Crushing blows.
- **Warrior.** The Protection Warrior of wowsims with its item pool set, for comparison. The items are not the same.

| Case | Block | Crushing blows | Damage taken each sec | Threat each sec |
| --- | --- | --- | --- | --- |
| Paladin, live | 43.3% | 10.1% | 282 | 1,453 |
| Paladin, Redoubt (C-P1) | 54.8% | 1.1% | 253 (−10%) | 1,502 (+3%) |
| Paladin, C-P1 with 4–20% | 54.6% | 1.1% | 253 (−10%) | 1,502 (+3%) |
| Warrior | 57.0% | 1.0% | 298 | 1,921 |

- **Result.** With Redoubt (C-P1), the Paladin has the crushing blows of the Warrior and takes 15% less damage than the Warrior. The live Paladin takes 5% less damage. With 4–20%, the crushing blows and the damage taken are the same as with C-P1 on a normal boss (1.1%, 253). Against fast bosses and bosses with two weapons, 4–20% gives up to 1% more damage taken than C-P1. Thus, keep Redoubt at 6–30% with the trigger.
- **Consumables.** Without Paladin consumables (Demonic Rune only), the Paladin with C-P1 took 13% more damage than the Warrior (live: 28% more).
- **Threat.** More blocks give more Holy Shield damage. Thus, threat increases by 3%. Since 13 November, the live Redoubt rolls on each melee swing or ability, avoided attacks included. Thus, C-P1 adds less than before (+7%). The Warrior value has Defensive Stance +80% and Defiance 20% (hotfix of 4 November).
- **Fast bosses and bosses with two weapons.** Both tanks take more crushing blows. With C-P1, the Paladin is 0.2–0.8 points below the Warrior. With 4–20%, it is 0.2–0.7 points below (Crushing blows, part 3).
- **5 min fights.** The results are the same: crushing blows 10.2% → 1.2%, damage taken −10%.
- **Toughness removal (C-P13).** Without Toughness, damage taken increases by 2% (see Toughness removal, C-P13).
- **Not in the sim.** The sim does not have a threat transfer between tanks or Lay on Hands. Thus, it does not include Shoulder the Burden (C-P5) and Devoted Sacrifice (C-P11). Their values stay as in Analysis.

