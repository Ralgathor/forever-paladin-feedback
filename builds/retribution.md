# Retribution: best damage builds and stat weights

This file gives the best damage builds on one target and on groups, for the live and the proposed trees of calculator version 6. The values come from wowsims Forever (commit fd919354c of 21 December 2026, see [README](README.md)). The stat weights are older (part 3).

## Summary

| Case | Best build | Points | Live code | Proposed code | RB4: DPS | RB1: DPS |
| --- | --- | --- | --- | --- | --- | --- |
| Raid, one boss | RB4 | 12/8/31 | [`b2050050002-503-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2050050002-503-05233011201301351) | [`v6p050050002-503-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050050002-503-05233011201301351) | 930 | 927 |
| Raid, 3 enemies | RB4 | 12/8/31 | The same | The same | 1,166 | 1,158 |
| Raid, 5 enemies | RB4 | 12/8/31 | The same | The same | 1,325 | 1,317 |
| Fresh 60 | RB1 | 14/6/31 | [`b2050250002-501-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2050250002-501-05233011201301351) | [`v6p050250002-501-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050250002-501-05233011201301351) | 290 | 314 |

- **RB4 is RB1 with Precision 3 in place of Reverence.** The raid buffs fill the mana, thus Reverence has no value there.
- **The gain in a raid is small.** On one boss, RB4 has +0.2% (4 random seeds), in 3 min and in 8 min. On 3 and 5 enemies, it has +0.6–0.7%.
- **At fresh 60, RB1 is the build.** With no buffs and no consumables, RB4 has 7.8% less damage. There, mana is the limit. Use RB1 also in a raid with few buffs. With only five raid buffs (Mark of the Wild, Battle Shout, and the Blessings of Kings, Wisdom and Might), RB4 has 0.7–0.8% less damage.
- **One build for one target and for groups.** A group changes the rotation, not the talents.
- **The live and proposed trees give the same damage.** Sanctified Judgement (C-R3) at 3/3 is the same as in the live trees.
- **Stat weights.** In a raid, Expertise rating is the best stat for each point, then Haste rating and Crit rating (part 3).

## 1. Method

- **Sim.** wowsims Forever, master of 21 December 2026 (commit fd919354c). The proposed trees use the flag of Sanctified Judgement (C-R3).
- **Fight.** 3 min, level 63 enemies, 3,000 iterations. "Raid" is full raid buffs and debuffs, with consumables. "Fresh 60" is no buffs, no debuffs and no consumables.
- **Small differences** use 4 random seeds, the same for the two builds.
- **Gear.** The pre-raid Retribution set of 14 December with its enchants ([wowsims link](https://ralgathor.github.io/forever-paladin-feedback/sets/build-retribution.html)).
- **Rotation.** One boss: the default rotation of wowsims Forever. Groups: Consecration before Holy Strike (`models/wowsims-b2/apl/fb_aoe.apl.siml`), +1.3–1.4% against the default rotation.
- **Talent search.** A hill climb (`models/wowsims-b2/build_search/bsearch.py`), then tests of selected builds (`cand.py`) and a filler check (`ablate.py`).

## 2. Builds

### RB4 (raid)

[`v6p050050002-503-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050050002-503-05233011201301351) (12/8/31).

- Holy: Divine Strength 5, Improved Seals 5, Holy Conduit 2.
- Protection: Divine Intellect 5, Precision 3.
- Retribution: Benediction 5, Improved Judgement 2, Conviction 3, Sanctified Judgement 3, Unyielding Faith 1, Seal of Command, Pursuit of Justice 2, Sacred Arbiter, Two-Handed Weapon Specialization 3, Repentance, Vengeance 3, Champion of the Light 5, Unsealed Wrath.

### RB1 (fresh 60)

[`v6p050250002-501-05233011201301351`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p050250002-501-05233011201301351) (14/6/31).

- Holy: Divine Strength 5, Reverence 2, Improved Seals 5, Holy Conduit 2.
- Protection: Divine Intellect 5, Precision 1.
- Retribution: the same as RB4.

### Other tests

| Test | Result |
| --- | --- |
| Reverence 2 in place of Holy Conduit 2 (RB4) | −1.1% in 3 min, −2.7% in 8 min |
| Deflection 5 in place of Benediction 5 (RB4) | −1.0% in 8 min |
| Consecrated Ground, with no Unsealed Wrath | −11% on one boss, −7% on 3 enemies, −6% on 5 enemies |

- **Holy Conduit is the better mana talent in a raid.** Consecration costs less mana.
- **6 points only open rows.** Champion of the Light needs them in rows 1–3. Sanctified Judgement 3, Unyielding Faith 1 and Pursuit of Justice 2 give mana, Fear protection and movement speed. In 3 min with full buffs, they give 0.4% damage or less.
- **Repentance is required** for Unsealed Wrath.

## 3. Stat weights

**Older values.** They come from commit a0c26b1758 of 29 November 2026, with the set of 28 November and build RB1. The "proposed" columns use an earlier version of the proposals. The numbers of other dates below are for the record.

Each stat + a small amount (20 Strength, Agility or Intellect, 40 spell damage or Attack Power, 10 rating). DPS gain for each point, divided by the gain of 1 Strength. Build RB1.

| Stat | Live, raid | Proposed, raid | Live, fresh 60 |
| --- | --- | --- | --- |
| DPS for 1 Strength | 0.51 | 0.51 | 0.21 |
| Strength | 1.00 | 1.00 | 1.00 |
| Agility | 0.74 | 0.73 | 0.76 |
| Intellect | 0.61 | 0.61 | 3.93 |
| Spell damage | 0.78 | 0.78 | 0.86 |
| Attack Power | 0.40 | 0.40 | 0.46 |
| Hit rating | 0.36 | 0.32 | 0.33 |
| Crit rating | 1.05 | 1.05 | 1.14 |
| Haste rating | 1.39 | 1.43 | 0.90 |
| Expertise rating | 2.22 | 2.18 | 1.33 |

- **Expertise rating** has the most value for each point in a raid: 2.2 Strength (18 November: 2.3).
- **Spell damage is 0.8 Strength.** Seals, Judgements, Holy Strike and Consecration use spell damage.
- **Haste rating is 1.4 Strength** (18 November: 0.9; 15 November: 1.4; 13 November: 1.0; all three judgements ranged: 0.7; 129fcd89e: 0.9; 52471a100: 1.3; 11 November: 1.8). More swings give more Windfury Totem strikes, and each Windfury strike procs the Seal (since commit 6084403a9). Since commit 9f254e8d8, Windfury Totem procs from auto attacks, not from Holy Strike.
- **Hit rating has little value in this set.** It is 0.3–0.4 Strength (18 November: 0.4; 15 November: 0.1; 13 November: 0.6; all three ranged: 0.2; 52471a100: 0.4; 11 November: 1.0). The value changes much from one commit and set to the next. The cause of this change is not known.
- **At fresh 60, mana limits the damage.** Intellect is 3.9 Strength (18 November: 2.0; 15 November: 1.3; 13 November: 1.2; 129fcd89e: 1.6) and Expertise rating 1.3 Strength. Hit rating is 0.3 Strength (18 November: 0.05). Haste rating is 0.9 Strength (18 November: −0.6; 15 November: 0.3; 13 November: 0.4; all three judgements ranged: 0.7; 52471a100: 0.9; 11 November: −0.27). The fresh 60 weights change much from one set to the next. With the wowsims default set, Haste rating was 2.3 Strength.

## 4. Limits

- The values come from wowsims, not from combat logs. The wowsims rotation is made for RB1.
- The talent search gives a good build, not a proven best build.
- The values are for the pre-raid set. A change of gear changes them.
- The builds and values of 29 November (RS1, RS2 and RS3) are in the history of the repository.
