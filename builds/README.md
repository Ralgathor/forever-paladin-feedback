# Best builds and stat weights

This folder gives the best build and the stat weights of each spec. It uses the live trees and the proposed trees of calculator version 6. It also gives a talent order to level up. This folder is a reference. It does not change a proposal.

For EP lists to import in Sixty Upgrades (live talents, game build 1.60.1.71309 with the class hotfixes of 4 December 2026), see [statweights](../statweights/README.md).

| Spec | File | Best proposed build | Best live build |
| --- | --- | --- | --- |
| Holy (healer) | [holy.md](holy.md) | HB2, 31/12/8: [`v6p50320115202101251-50122000000000002-0503`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p50320115202101251-50122000000000002-0503) | HB1, 38/5/8: [`b250325115202121251-5-0503`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b250325115202121251-5-0503) |
| Protection (tank) | [protection.md](protection.md) | PS1, 0/34/17: [`v6p-3530110213501531-53233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-3530110213501531-53233000001) | BS2, 0/35/16: [`b2-05302102313501531-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102313501531-52233000001), or BS1 for more threat |
| Retribution (damage), raid and fresh 60 | [retribution.md](retribution.md) | RB1, 14/6/31: [`v6p050250002-501-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050250002-501-05233011201301351) | RB1, 14/6/31: [`b2050250002-501-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2050250002-501-05233011201301351) |
| Shockadin (Holy Shock damage), raid and fresh 60 | [shockadin.md](shockadin.md) | SB1, 23/0/28: [`v6p05025210221021--0523330110130033`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p05025210221021--0523330110130033) | SB1, 23/0/28: [`b205025210221021--0523330110130033`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b205025210221021--0523330110130033) |
| Level-up (live) | [level-up.md](level-up.md) | — | Ends at RB1 |

## Main results

| Spec | Measure | Proposed | Live | Proposed against live |
| --- | --- | --- | --- | --- |
| Holy | Healing each sec, raid, 5 min | 732 | 487 | +50% |
| Holy | Healing each sec, one tank, 5 min | 674 | 578 | +17% |
| Protection | Threat each sec | 1,514 | 1,468 | +3.1% |
| Protection | Damage taken each sec | 255 | 276 | −8% |
| Protection | TMI (lower is better) | 31.4 | 36.8 | −15% |
| Retribution | DPS, raid | 942 | 942 | 0% |
| Retribution | DPS, fresh 60 | 340 | 323 | +5.3% |
| Shockadin | DPS, raid | 854 | 854 | 0% |
| Shockadin | DPS, fresh 60 | 300 | 278 | +7.8% |

- **Holy.** These values are from before 12 December 2026: C-H1, C-H8, C-H9 and the 50% part of C-H7 are withdrawn, and the hotfixes of 15 December change the live healing (Analysis, Healing, part 12). Light's Vigil (C-H7) gave the raid healing: the live spell for 50% of the mana cost. Oath of Light 30% (C-H8) gave the one-tank healing. Reverence 50% (C-H1) gave +4–10% healing, more in long fights. HB2 takes Devoted Sacrifice (C-P11) with the free points.
- **Protection.** Redoubt (C-P1) removes almost all crushing blows and adds threat with more Holy Shield blocks. Since commit 3633d376a (11 November), wowsims applies the block proc of Argent Defender only on a proc. Thus, the live builds have less block than on 9 November, and the gain is larger. Righteous Fury (C25) multiplies all threat by 1.42.
- **Retribution.** Reverence 50% (C-H1, withdrawn on 12 December 2026) gave +5.3% at fresh 60 with the item pool set of 28 November on commits dc09e002f0 and a0c26b1758 (5 min fight: +4.8%). Earlier values: ad6b13af8 +3.9% (without the enchants of 18 November evening: +4.0%), 6084403a9 −0.1%, 8c7b5a5f5 −0.5%, all three judgements ranged −0.2%, 129fcd89e +0.1%, set of 12 November on 52471a100 +1.0%, set of 11 November −0.9%. In a raid, the proposed and live trees give the same damage. The 942 DPS use 3 min fights. Analysis, Damage gives 939 DPS with the 2 min wowsims test run.

  Commit dc09e002f0 (27 November) gives RB1 −0.8%: Judgement of Command has one weapon proc roll for each hit. The set of 28 November (three pieces of Justice Battlegear, Chained Essence of Eranikus) gives +2.6%. The enchants of 18 November evening give RB1 +0.5%. Commit ad6b13af8 (18 November) and the new set with Destiny give RB1 +2.8%. Commit 6084403a9 (15 November) gives RB1 +6%: the Seals now proc from the Windfury Totem strike. The ranged Judgement of Righteousness and Judgement of Fury (hotfixes of 11 November) and the Two-Handed Weapon Specialization fix give RB1 −0.7 to −0.9%. Judgement of Command is melee again (late hotfix of 13 November). With all three judgements ranged, the loss was −1.5%. The Hand of Justice change of commit 129fcd89e gives RB1 −2%. The new Windfury Totem rule of 9 November gives RB1 −11% in a raid.
- **Shockadin.** SB1 is 91% of RB1 in a raid, with the item pool Shockadin set of 28 November (Destiny, Frozen Heart of the Mountain). Earlier: 18 November: 89%; 15 November: 92%; 13 November: 97%; 8 November: 89%. The Windfury Totem strike gives RB1 more Seal procs than SB1, and Destiny gives RB1 more damage. Reverence 50% (C-H1) gives +7.8% at fresh 60 with the set of 28 November on commits dc09e002f0 and a0c26b1758 (set of 11 November on ad6b13af8: +2.0%; 6084403a9: +2.1%; 129fcd89e: +0.3%; set of 9 November: +8.0%). Light's Vigil (C-H7) gives a build with 31 Holy points +10.6%, but this build stays 7% below SB1.

## Common rules

- **Codes.** All build codes load with 51 points. The level-up codes show the points at a lower level. A code that starts with `v6p` opens the proposed trees. A code that starts with `b2` opens the live trees.
- **Sim.** wowsims Forever, master of 29 November 2026 (commit a0c26b1758). Judgement of Righteousness and Judgement of Fury are ranged attacks, as in the hotfixes of 11 November. Judgement of Command is a melee attack, as in the late hotfix of 13 November. wowsims now has these rules itself. The proposals are flags (`models/wowsims-b2`). 3 min, one level 63 boss, 3,000 iterations.
- **Gear.** The item pool sets, the same item pool as Analysis, Damage and Threat (no raid, PvP, Zul'Gurub, Ahn'Qiraj or Revered and Exalted reputation items, item level 63 or lower). This folder uses the enchants and consumables of 28 November, the Protection set of 29 November and the Retribution and Shockadin sets of 28 November. Since 18 November evening, the enchants obey the same rules for all specs (Analysis, Threat, part 6, and Analysis, Damage, part 7): [Protection Paladin](https://ralgathor.github.io/forever-paladin-feedback/sets/tank-pool-protection-paladin.html), [Retribution](https://ralgathor.github.io/forever-paladin-feedback/sets/build-retribution.html) and [Shockadin](https://ralgathor.github.io/forever-paladin-feedback/sets/build-shockadin.html). The talent search ran with the wowsims default sets. Level-up uses leveling gear (level-up.md).
- **Holy.** wowsims Forever has no Holy healing sim. The Holy values come from the healing model (`models/beta-30-oct/healing_b2.py`), with 175% critical heals (Holy Power 5/5, main hypothesis).
- **Stat weights.** Each stat changes by a small amount, with the same random seed for all runs. The reference stat is 1.00: healing power for Holy, Strength for Retribution, spell damage for the Shockadin. For Protection, the table gives the change for each point.
- **Talent search.** A hill climb in wowsims (`models/wowsims-b2/search.py`). It gives a good build, not a proven best build.

## Sources

- Damage and tank: talent search in wowsims Forever (commit 895cd67f9, default sets). Builds and stat weights again on commit a0c26b1758 with the item pool sets (earlier runs: `logs/finals_*_dc09e002f.log` and `logs/finals_*_ad6b13af8.log`). Scripts and logs in `models/wowsims-b2` (`search.py`, `finals.py`, `logs/finals.log`).
- Shockadin: talent search in wowsims Forever (commit 6ee3c30f35, wowsims Holy Shock set). The builds and stat weights ran again on commit a0c26b1758, with the item pool set of 28 November (`search.py`, `finals.py shock`, `logs/finals_shock.log`).
- Healer: healing model and stat weights (`models/beta-30-oct/holy_builds_b2.py`).
- Level-up: wowsims Forever (commit 895cd67f9), live talents (`models/wowsims-b2/levelup.py`).
- The earlier files (trees of 18 October, calculator version 5) are in the history of the repository.
