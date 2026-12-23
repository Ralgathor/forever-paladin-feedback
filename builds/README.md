# Best builds and stat weights

This folder gives the best build and the stat weights of each spec. It uses the live trees and the proposed trees of calculator version 6. It also gives a talent order to level up. This folder is a reference. It does not change a proposal.

For EP lists to import in Sixty Upgrades (live talents, game build 1.60.1.71309 with the class hotfixes of 4 December 2026), see [statweights](../statweights/README.md).

**Update of 23 December 2026.** The Holy, Protection and Retribution builds use wowsims master fd919354c of 21 December. This version has the hotfixes of 15 December and a Holy healing sim. A check removed each talent from a build to find points with no effect. The Shockadin, the level-up order and all stat weights keep their older values (see Sources: most are from wowsims commit a0c26b1758 of 29 November 2026).

| Spec | File | Best proposed build | Best live build |
| --- | --- | --- | --- |
| Holy (healer) | [holy.md](holy.md) | HB4, 31/12/8: [`v6p50320215012101251-50122000000000002-0503`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p50320215012101251-50122000000000002-0503) | HB3, 31/8/12: [`b250320215012101251-50012-052300002`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b250320215012101251-50012-052300002) |
| Protection (tank), most fights | [protection.md](protection.md) | PS2, 1/34/16: [`v6p01-05302102135015312-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p01-05302102135015312-52233000001) | BS2, 0/35/16: [`b2-05302102313501531-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102313501531-52233000001) |
| Protection (tank), more threat | [protection.md](protection.md) | PI1, 10/31/10: [`v6p05005-3530110213201531-5023`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p05005-3530110213201531-5023) | BS1, 10/31/10: [`b205005-05302102213201531-5023`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b205005-05302102213201531-5023) |
| Protection (tank), more survival | [protection.md](protection.md) | PS2 | BS3, 0/37/14: [`b2-05302102513501531-51233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102513501531-51233) |
| Retribution (damage), raid | [retribution.md](retribution.md) | RB4, 12/8/31: [`v6p050050002-503-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050050002-503-05233011201301351) | RB4, 12/8/31: [`b2050050002-503-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2050050002-503-05233011201301351) |
| Retribution (damage), fresh 60 | [retribution.md](retribution.md) | RB1, 14/6/31: [`v6p050250002-501-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050250002-501-05233011201301351) | RB1, 14/6/31: [`b2050250002-501-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2050250002-501-05233011201301351) |
| Shockadin (Holy Shock damage), raid and fresh 60 | [shockadin.md](shockadin.md) | SB1, 23/0/28: [`v6p05025210221021--0523330110130033`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p05025210221021--0523330110130033) | SB1, 23/0/28: [`b205025210221021--0523330110130033`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b205025210221021--0523330110130033) |
| Level-up (live) | [level-up.md](level-up.md) | — | Ends at RB1 |

## Main results

| Spec | Measure | Proposed | Live | Proposed against live |
| --- | --- | --- | --- | --- |
| Holy | Healing each sec, raid, 5 min | 469 | 460 | +2.0% |
| Holy | Healing each sec, one tank, 5 min | 602 | 602 | 0% |
| Protection | Threat each sec, one boss | 1,712 | 1,680 | +1.9% |
| Protection | Damage taken each sec, one boss | 237 | 253 | −6% |
| Protection | TMI, one boss (lower is better) | 17.5 | 20.1 | −13% |
| Protection | Crushing blows, one boss | 0.9% | 7.2% | −6.3 points |
| Retribution | DPS, raid | 930 | 930 | 0% |
| Retribution | DPS, fresh 60 | 314 | 314 | 0% |
| Shockadin (older values) | DPS, raid | 854 | 854 | 0% |

- **Holy.** One set of healing talents is the best in all cases: one tank or a raid, 1 to 10 min. The rotation changes, not the talents. The values are raw healing, with no overhealing. Oath of Light (C-H12) gives the raid gain.
- **Protection.** BS2 and PS2 are the builds for most fights. On one boss, Redoubt (C-P1) removes almost all crushing blows. On 3 and 5 enemies, PS2 and BS2 are almost equal. The threat builds give +2–3% threat in a 3 min fight, for 2–4% more damage taken.
- **Retribution.** RB4 has 0.2% more damage than RB1 on one boss with full raid buffs, and 0.6–0.7% more on groups. At fresh 60 with no buffs, RB4 has 8% less damage than RB1. There, Reverence is necessary for mana.
- **Shockadin.** These values are from commit a0c26b1758. On that commit, RB1 has 942 DPS, thus SB1 is 91% of RB1 in a raid ([shockadin.md](shockadin.md)).

## Common rules

- **Codes.** All build codes load with 51 points. The level-up codes show the points at a lower level. A code that starts with `v6p` opens the proposed trees. A code that starts with `b2` opens the live trees.
- **Sim.** wowsims Forever, master of 21 December 2026 (commit fd919354c). The proposals are flags (`models/wowsims-b2`): Oath of Light (C-H12), Redoubt (C-P1), Toughness removal (C-P13) and Sanctified Judgement (C-R3). 3 min, one level 63 boss, 3,000 iterations. The small differences and the 8 min fights use 4 other random seeds.
- **Gear.** Protection and Retribution use the pre-raid sets of 14 December, with their enchants (no raid, PvP or high reputation items): [Protection Paladin](https://ralgathor.github.io/forever-paladin-feedback/sets/tank-pool-protection-paladin.html) and [Retribution](https://ralgathor.github.io/forever-paladin-feedback/sets/build-retribution.html). Holy uses the wowsims default Holy set. The Shockadin uses its set of 28 November ([Shockadin](https://ralgathor.github.io/forever-paladin-feedback/sets/build-shockadin.html)). Level-up uses leveling gear (level-up.md).
- **Holy.** wowsims Forever now has a Holy healing sim. Its targets take no damage, thus it counts no overhealing. The healing model (Analysis, Healing) stays the source for the comparison with other healers.
- **Stat weights.** Each stat changes by a small amount, with the same random seed for all runs. The reference stat is 1.00: healing power for Holy, Strength for Retribution, spell damage for the Shockadin. For Protection, the table gives the change for each point.
- **Talent search.** A hill climb in wowsims (`models/wowsims-b2/build_search`), then tests of selected builds. It gives a good build, not a proven best build.

## Sources

- Holy, Protection and Retribution builds: `models/wowsims-b2/build_search` (scripts, `builds.json` and logs, commit fd919354c).
- Shockadin and the stat weights of Protection and Retribution: commit a0c26b1758 (`models/wowsims-b2/search.py`, `finals.py`, `logs/finals*.log`).
- Holy stat weights: healing model (`models/beta-30-oct/holy_builds_b2.py`), from before the hotfixes of 15 December.
- Level-up: wowsims Forever (commit 895cd67f9), live talents (`models/wowsims-b2/levelup.py`).
- The earlier files (trees of 18 October, builds of 29 November) are in the history of the repository.
