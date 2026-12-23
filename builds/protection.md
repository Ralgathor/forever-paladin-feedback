# Protection: best tank builds and stat weights

This file gives the best tank builds for the live trees and for the proposed trees of calculator version 6. The values come from wowsims Forever (commit fd919354c of 21 December 2026, see [README](README.md)). The stat weights are older (part 3).

## Summary

One boss, 3 min, with the pre-raid threat set:

| Trees | Build | Points | Use | Code | Threat each sec | Damage taken each sec | TMI | Crushing blows |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Live | **BS2** | 0/35/16 | Most fights | [`b2-05302102313501531-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102313501531-52233000001) | 1,680 | 253 | 20.1 | 7.2% |
| Live | BS1 | 10/31/10 | More threat | [`b205005-05302102213201531-5023`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b205005-05302102213201531-5023) | 1,711 | 263 | 21.2 | 8.2% |
| Live | BS3 | 0/37/14 | More survival | [`b2-05302102513501531-51233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102513501531-51233) | 1,642 | 248 | 19.6 | 7.2% |
| Proposed | **PS2** | 1/34/16 | Most fights | [`v6p01-05302102135015312-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p01-05302102135015312-52233000001) | 1,712 | 237 | 17.5 | 0.9% |
| Proposed | PI1 | 10/31/10 | More threat | [`v6p05005-3530110213201531-5023`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p05005-3530110213201531-5023) | 1,756 | 241 | 17.6 | 1.0% |

The same builds in other cases:

| Build | 8 min: threat each sec | 8 min: damage taken each sec | 3 enemies: threat each sec | 5 enemies: threat each sec | Survival set: threat each sec | Survival set: damage taken each sec | Survival set: TMI |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **BS2** | 1,676 | 256 | 2,544 | 3,054 | 1,502 | 181 | 13.4 |
| BS1 | 1,668 | 266 | 2,595 | 3,113 | 1,528 | 189 | 14.3 |
| BS3 | 1,637 | 251 | 2,506 | 3,016 | 1,469 | 178 | 13.1 |
| **PS2** | 1,711 | 241 | 2,552 | 3,055 | 1,508 | 183 | 13.6 |
| PI1 | 1,727 | 247 | 2,601 | 3,115 | 1,543 | 186 | 13.7 |

- **BS2 and PS2 are the builds for most fights.** They have the best balance of threat and survival, in short and long fights.
- **More threat: BS1 and PI1.** Use them when the damage dealers must wait for threat, in short fights and on groups. In a 3 min fight, BS1 has +1.9% threat for 4.0% more damage taken. PI1 has +2.5% threat for 1.8% more damage taken.
- **BS1 has no gain in long fights.** It has no Benediction and no Sanctified Judgement, thus its mana is low. In 8 min, it has 0.4% less threat than BS2. PI1 has Divine Intellect 3, and keeps +1.0%.
- **More survival: BS3.** Use it against a boss with large melee hits. It has 1.9% less damage taken for 2.3% less threat. The gear has more effect: the survival set gives 28% less damage taken for 11% less threat.
- **Proposed against live.** PS2 has 1.9% more threat than BS2, 6% less damage taken and a 13% better TMI. On one boss, Redoubt (C-P1) removes almost all crushing blows. With the survival set, BS2 has few crushing blows (1.7%). There, PS2 takes 1.4% more damage than BS2, because Toughness is removed.
- **Groups.** On 3 and 5 enemies, the gain is small. PS2 and BS2 have the same threat to 0.3%, and the damage taken changes by −1.2% and +0.9%. Crushing blows go from 7.0% to 5.0% on 3 enemies, and from 8.6% to 7.7% on 5 enemies.
- **Stat weights.** For threat, Expertise rating is the best stat for each point, then Hit rating, spell damage and Crit rating. For survival, Stamina, Defense rating and Block value (proposed trees) are the best (part 3).

## 1. Method

- **Sim.** wowsims Forever, master of 21 December 2026 (commit fd919354c). The proposed trees use flags for Redoubt (C-P1), Toughness removal (C-P13) and Sanctified Judgement (C-R3).
- **Fight.** 3 min, one level 63 boss that attacks the Paladin from the front, full buffs, 3,000 iterations. The 8 min fights use 4 random seeds with 700 iterations each. With 3 or 5 enemies, each enemy hits for 1/3 of the boss.
- **Gear.** The pre-raid sets of 14 December: [threat set](https://ralgathor.github.io/forever-paladin-feedback/sets/tank-pool-protection-paladin.html) and [survival set](https://ralgathor.github.io/forever-paladin-feedback/sets/tank-surv-protection-paladin.html), with the full threat consumables (Analysis, Threat, part 6). The survival set has Greater Stoneshield Potion.
- **TMI.** The damage intake value of wowsims with a 6 sec window: less is better.
- **Talent search.** A hill climb (`models/wowsims-b2/build_search/bsearch.py`), then tests of selected builds (`cand.py`). A climb moves 1 or 2 points. Improved Seals needs 10 points, thus the climb does not find it. BS1 and PI1 are selected by hand.
- **Filler check.** `ablate.py` removes each talent from a build and measures the change with 4 random seeds.

## 2. Builds

### Live: BS2, BS1 and BS3

- **BS2** ([`b2-05302102313501531-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102313501531-52233000001), 0/35/16).
  - Protection: Redoubt 5, Precision 3, Sacred Duty 2, Templar's Bulwark, Shield Specialization 2, Toughness 3, Swift Judgement, Improved Righteous Fury 3, Anticipation 5, Holy Shield, Reckoning 5, Iron Creed 3, Shieldsworn.
  - Retribution: Deflection 5, Benediction 2, Improved Judgement 2, Conviction 3, Sanctified Judgement 3, Sacred Arbiter.
- **BS1** ([`b205005-05302102213201531-5023`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b205005-05302102213201531-5023), 10/31/10). Divine Strength 5 and Improved Seals 5. The points come from Anticipation 3, Toughness 1, Benediction 2, Sanctified Judgement 3 and Sacred Arbiter.
- **BS3** ([`b2-05302102513501531-51233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#b2-05302102513501531-51233), 0/37/14). Toughness 5. The points come from Sacred Arbiter and Benediction 1.

### Proposed: PS2 and PI1

- **PS2** ([`v6p01-05302102135015312-52233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p01-05302102135015312-52233000001), 1/34/16).
  - Holy: Divine Strength 1.
  - Protection: Redoubt 5, Precision 3, Sacred Duty 2, Templar's Bulwark, Shield Specialization 2, Swift Judgement, Improved Righteous Fury 3, Anticipation 5, Holy Shield, Reckoning 5, Iron Creed 3, Shieldsworn, Devoted Sacrifice 2.
  - Retribution: Deflection 5, Benediction 2, Improved Judgement 2, Conviction 3, Sanctified Judgement 3, Sacred Arbiter.
- **PS2 replaces PS1** ([`v6p-3530110213501531-53233000001`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-3530110213501531-53233000001), 0/34/17). PS1 has Divine Intellect 3 only to open the rows. PS2 takes Devoted Sacrifice (C-P11) and one more point of Sacred Duty in its place. The threat and the damage taken stay the same (0.1% in 3 min).
- **PI1** ([`v6p05005-3530110213201531-5023`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p05005-3530110213201531-5023), 10/31/10). Divine Strength 5 and Improved Seals 5. The points come from Anticipation, Benediction, Sanctified Judgement and Sacred Arbiter. It keeps Divine Intellect 3: in 8 min fights, it gives 0.5% more threat than Devoted Sacrifice.
- **PT1** ([`v6p-3530110213501531-54233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-3530110213501531-54233), 0/34/17) is PS1 with Benediction 4 in place of Sacred Arbiter. It has 2.3% less threat (1,671).
- **Dungeon tank** ([`v6p-353011021350153102-52233`](https://ralgathor.github.io/forever-paladin-feedback/calculator/#v6p-353011021350153102-52233), 0/36/15): PT1 with Reach of Law 2 in place of Benediction 2. Judgement and Swift Judgement then pull from 20 yards with Seal of Fury. wowsims does not model the pull.

### Value of each talent

The change of threat without the talent, on the first threat build of the search, one boss, 3 min.

| Talent | Threat |
| --- | --- |
| Holy Shield | −17.8% |
| Shieldsworn | −12.4% |
| Shield Specialization | −4.7% |
| Iron Creed | −3.9%, and 6.5% more damage taken |
| Precision | −3.8% |
| Reckoning | −3.6% |
| Conviction | −3.0% |
| Improved Judgement | −2.5% |
| Sacred Arbiter | −2.3% |
| Benediction, Sanctified Judgement, Sacred Duty | About 0% |

- **Benediction and Sanctified Judgement have value only in long fights.** A survival build with Divine Strength 4 in their place loses 2.1% of its threat in 8 min. They also open the row of Sacred Arbiter.
- **Sacred Duty opens row 3.** It also decreases the cooldowns of Divine Shield, Divine Protection and Templar's Bulwark.
- **Vindication gives nothing in a raid.** Its effect does not stack with the Attack power debuffs of the raid.

## 3. Stat weights

**Older values.** They come from commit a0c26b1758 of 29 November 2026, with the set of that date, builds BS2 and PT1. The numbers of the other commits below are for the record.

Each stat + a small amount (20 Strength, Agility, Stamina or Intellect, 40 spell damage, 40 Attack power, 10 rating, 20 Block value, 200 armor). The table gives the change for each point. A negative change of damage taken or TMI is better.

| Stat | BS2 threat | BS2 damage taken | BS2 TMI (10 points) | PT1 threat | PT1 damage taken | PT1 TMI (10 points) |
| --- | --- | --- | --- | --- | --- | --- |
| Strength | +0.36 | −0.01 | −0.02 | +0.34 | −0.02 | −0.03 |
| Agility | +0.31 | −0.25 | −0.26 | +0.24 | −0.31 | −0.30 |
| Stamina | 0 | +0.01 | −0.74 | 0 | 0 | −0.61 |
| Intellect | +0.01 | 0 | 0 | +0.01 | 0 | −0.01 |
| Spell damage | +0.87 | −0.02 | −0.02 | +0.86 | −0.02 | −0.02 |
| Attack power | +0.17 | 0 | 0 | +0.16 | 0 | 0 |
| Hit rating | +1.21 | −0.01 | −0.13 | +1.51 | +0.04 | +0.03 |
| Crit rating | +0.67 | −0.01 | 0 | +0.64 | −0.01 | −0.02 |
| Expertise rating | +2.02 | −0.25 | −0.43 | +2.04 | −0.21 | −0.29 |
| Defense rating | −0.19 | −0.60 | −0.81 | −0.41 | −0.56 | −0.49 |
| Block rating | +0.59 | −0.07 | −0.19 | +0.04 | +0.01 | +0.04 |
| Block value | 0 | −0.24 | −0.28 | 0 | −0.30 | −0.44 |
| Dodge rating | −0.04 | −0.27 | −0.23 | −0.22 | −0.36 | −0.29 |
| Parry rating | −0.02 | −0.24 | −0.26 | −0.14 | −0.26 | −0.20 |
| Armor | 0 | −0.02 | −0.04 | 0 | −0.02 | −0.03 |

- **Threat.** Expertise rating gives the most threat for each point. Spell damage gives 2.4–2.5 times the threat of Strength, and Hit rating 3.4–4.4 times. The threat set of 29 November has less Hit rating: Bracers of Valor replace Gargantuan Wristguards. Thus, each point of Hit rating gives more threat. On commit dc09e002f0 (set of 28 November, more Hit rating), Hit rating gave 1.7 times. On commit ad6b13af8, Hit rating gave 3.6–3.7 times, and on commit 6084403a9 4.8–5.0 times. With the survival set, Hit rating and Expertise rating stay the best stats.
- **Crit rating, Attack power and Intellect.** Crit rating gives +0.64–0.67 threat each sec for each point, about 1.8–1.9 times Strength, and almost no survival. Attack power gives +0.16–0.17 for each point, less than half of Strength. Intellect gives almost nothing in a 3 min fight.
- **Survival.** With Redoubt, Stamina gives the best TMI for each point. Without Redoubt (BS2), Defense rating gives the best TMI, then Stamina (−0.81 and −0.74). Defense rating gives the largest decrease of damage taken.
- **Block rating has almost no value with Redoubt (C-P1).** With Redoubt, about 55% of the boss swings are blocks. Misses, dodges, parries and blocks fill almost all of the attack table.
- **Dodge and parry cost threat with Redoubt.** Each dodge or parry takes the place of a block. Holy Shield and Reckoning need the blocks.
- **Block value has more value with Redoubt:** about 55% of the swings are blocks, without Redoubt about 43%.
- **Block rating has value without Redoubt.** Without Redoubt, only about 43% of the swings are blocks. Each point of Block rating gives +0.43–0.59 threat each sec (BS2 and BT1, the wowsims default build). The BT1 weights are in `models/wowsims-b2/logs/finals_full.log`.

## 4. Limits

- The values come from wowsims, not from combat logs. wowsims does not model Lay on Hands, thus Devoted Sacrifice (C-P11) has no value in the sim.
- The talent search gives a good build, not a proven best build.
- The values are for the pre-raid sets. A change of gear changes them.
- Dungeon enemies cannot hit with crushing blows. Thus, a dungeon tank has other choices (Analysis, Builds).
- The builds and values of 29 November are in the history of the repository.
