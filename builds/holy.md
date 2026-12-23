# Holy: best healing build, talent values and stat weights

This file gives the best healing build for the live and the proposed trees, and the value of each healing talent. These values come from the Holy sim of wowsims Forever (commit fd919354c of 21 December 2026, with the hotfixes of 15 December). The stat weights are older and come from the healing model.

## Summary

| Trees | Build | Points | Code |
| --- | --- | --- | --- |
| Proposed | HB4 | 31/12/8 | [`v6p50320215012101251-50122000000000002-0503`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p50320215012101251-50122000000000002-0503) |
| Live | HB3 | 31/8/12 | [`b250320215012101251-50012-052300002`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b250320215012101251-50012-052300002) |

| Case | Live: healing each sec | Live: healing for each mana | Proposed: healing each sec | Proposed: healing for each mana | Best rotation |
| --- | --- | --- | --- | --- | --- |
| One tank, 1 min | 1,139 | 5.78 | 1,139 | 5.78 | Holy Light and Holy Shock while mana % is above time left %, then Flash of Light |
| One tank, 5 min | 602 | 7.14 | 602 | 7.14 | The same |
| One tank, 10 min | 540 | 7.31 | 540 | 7.31 | Flash of Light, with Divine Favor on Holy Light |
| Raid, 1 min | 868 | 4.40 | 894 (+3.0%) | 4.54 | The same as one tank, 1 min |
| Raid, 5 min | 460 | 4.66 | 469 (+2.0%) | 5.13 | Live: Holy Shock and Holy Light. Proposed: Light's Vigil, Holy Shock, Flash of Light |
| Raid, 10 min | 401 | 5.15 | 409 (+2.0%) | 5.25 | Light's Vigil and Holy Shock only, with a wait for mana |

- **The talents do not change with the fight.** All healing talents fit in 51 points, in both trees. Thus, one build is the best for one tank, for raids, and for short and long fights. Only the rotation changes.
- **Mana is the limit in long fights.** In 5 and 10 min fights, the mana is empty before the end. Thus, the mana sets the limit of the total healing.
- **One tank gives 31–35% more healing than a raid (live trees).** Each heal on the tank has the Oath of Light bonus. In a raid, only the heals on the Oath target have it.
- **Proposed against live.** Oath of Light (C-H12) gives +2–3% in raids and nothing on one tank. On one tank, all heals already go to the Oath target.
- **These are raw values.** The sim targets take no damage, thus there is no overhealing. Do not compare these values with the healing model (Analysis, Healing).

## 1. Builds

### Live: HB3

[`b250320215012101251-50012-052300002`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b250320215012101251-50012-052300002) (31/8/12).

- Holy: Spiritual Focus 5, Healing Light 3, Reverence 2, Purifying Power 2, Divine Favor, Illumination 5, Divine Precision 1, Infusion of Light 2, Oath of Light, Holy Shock, Boundless Light 2, Holy Power 5, Light's Vigil.
- Protection: Divine Intellect 5, Guardian's Favor 1, Sacred Duty 2.
- Retribution: Benediction 5, Improved Judgement 2, Conviction 3, Pursuit of Justice 2.

### Proposed: HB4

[`v6p50320215012101251-50122000000000002-0503`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p50320215012101251-50122000000000002-0503) (31/12/8).

- Holy: the same as HB3.
- Protection: Divine Intellect 5, Precision 1, Guardian's Favor 2, Sacred Duty 2, Devoted Sacrifice 2.
- Retribution: Benediction 5, Conviction 3.

### The free points

- **The earlier builds HB1 (38/5/8) and HB2 (31/12/8) heal the same.** Five test cases give the same healing and the same mana use. The difference is only in the free points.
- **HB1 had 9 points with no use for a healer:** Improved Seals 5, Holy Conduit 2 and Consecrated Ground 2. HB3 puts them in talents with a use: saves, cheaper dispels, a shorter Silence and movement speed.
- **HB2 had 2 points with no use:** Holy Conduit 2. HB4 puts them in Purifying Power (cheaper dispels) and Divine Precision.
- **The free points are your choice.** The sim does not measure saves, dispels or movement.

## 2. Value of each talent

The change of healing without the talent, live trees (HB3). Each case uses the best of 10 rotations, 1,000 iterations.

| Talent | One tank, 1 min | One tank, 5 min | One tank, 10 min | Raid, 1 min | Raid, 5 min | Raid, 10 min |
| --- | --- | --- | --- | --- | --- | --- |
| Oath of Light | −28% | −30% | −33% | −5% | −7% | −7% |
| Reverence 2/2 and Illumination 5/5 (Illumination needs Reverence) | −15% | −18% | −24% | −11% | −9% | −10% |
| Illumination 5/5 | −11% | −11% | −14% | −8% | −5% | −5% |
| Healing Light 3/3 | −11% | −11% | −11% | −10% | −7% | −6% |
| Conviction 3/3 | −7% | −6% | −8% | −8% | −6% | −6% |
| Holy Shock (with Boundless Light and Light's Vigil) | −3% | −1% | 0% | −7% | −12% | −14% |
| Infusion of Light 2/2 | −6% | 0% | 0% | −1% | 0% | 0% |
| Holy Power 5/5 | −5% | −5% | −4% | −5% | −4% | −4% |
| Divine Favor | −4% | −3% | −2% | −3% | 0% | 0% |
| Divine Intellect 5/5 | −3% | −1% | −2% | −4% | −2% | −1% |
| Benediction 5/5 | −1% | 0% | 0% | −1% | −3% | −4% |
| Light's Vigil | 0% | 0% | 0% | 0% | 0% | 0% |
| Boundless Light 2/2 (Holy Shock on the Oath target) | 0% | 0% | 0% | 0% | 0% | 0% |

- **One tank.** Oath of Light gives the most, then the mana talents. Infusion of Light has value only in a short fight.
- **Raids.** In long fights, Holy Shock gives the most. Benediction makes it cheaper. In 1 min, the mana talents and Healing Light give more.
- **Boundless Light depends on the target.** With Holy Shock on random raid targets, it gives +4.5% in 1 min, +9.6% in 5 min and +11.0% in 10 min. In a real raid, the Oath target does not always need the heal. Thus, keep it.
- **Light's Vigil is one of two equal plans in raids.** Light's Vigil with Holy Shock, and Holy Shock with Holy Light, give almost the same healing in long fights (1.4% or less). Light's Vigil gives 6–10% more healing for each mana point. The healing model gives it more value: its 20% lower cost of 15 December gives about 10 points in raids (Analysis, Healing, part 12). The model counts overhealing, and Holy Light has more of it.

## 3. Stat weights

**Older values.** They come from the healing model with the live trees of 4 November, before the hotfixes of 4 and 15 December. Build HB1, 715 healing power, 175% critical heals. Each stat + a small amount (40 healing power, Intellect or Spirit, 10 MP5, 14 crit rating). Healing each sec after overhealing, divided by the gain of 1 healing power. The model has no haste.

| Stat | Raid, 3 min | Raid, 5 min | Raid, 10 min | One tank, 5 min |
| --- | --- | --- | --- | --- |
| Healing each sec for 1 healing power | 0.331 | 0.324 | 0.280 | 0.325 |
| Healing power | 1.00 | 1.00 | 1.00 | 1.00 |
| Intellect | 1.28 | 0.83 | 0.64 | 0.88 |
| Spirit | 0.43 | 0.44 | 0.69 | 0.46 |
| MP5 | 2.28 | 2.33 | 3.13 | 2.44 |
| Crit rating | 1.38 | 1.04 | 1.08 | 1.16 |

- **MP5 has the most value in all cases.** Its value increases with the fight length.
- **Intellect** gives mana and critical chance. In a short fight, the critical chance has more value.
- **Spirit** has little value: Reverence keeps only 30% of the Spirit regeneration during casts.
- **Crit rating** gives larger heals (175%) and Illumination mana.

## 4. Method and limits

- **Sim.** `go/feedback_holy_test.go` in `models/wowsims-b2`, with the wowsims default Holy set, its consumables and its buffs. One tank is 1 target. A raid is 9 targets in 2 parties.
- **Rotations.** Each case uses the best of 10 rotations (`build_search/mkapl.py`), at 3,000 iterations.
- **No overhealing.** In a real fight, Holy Light overheals more than Flash of Light. Thus, the sim gives Holy Light and Infusion of Light too much value.
- **No mana from other players,** for example Innervate. With more mana, long fights move toward the 1 min values.
- **Gear.** This folder has no gear search for Holy.
- The earlier values (healing model, HB1 and HB2) are in the history of the repository.
