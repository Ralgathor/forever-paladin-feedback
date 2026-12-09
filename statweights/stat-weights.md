# Paladin stat weights (WoW Forever, live)

These weights use the live talents of WoW Forever, game build 1.60.1.71309 with the class hotfixes of 4 December 2026. They come from wowsims Forever, commit acf2abe of 5 December 2026. They include no proposals. For the method and the import files, see the [README](README.md).

## Setup

- Gear: wowsims level 60 pre-raid presets, full raid buffs and debuffs, Human.
- Fight: 3 min, one level 63 boss, 20,000 iterations. Each stat changes by a small step up and down, with the same random seed.
- Units: hit, crit, haste, expertise, dodge, parry and block are for +1%, not for 1 rating point. wowsims conversions: 10 rating = 1% hit, haste or expertise; 14 rating = 1% crit; 12 = 1% dodge; 15 = 1% parry; 5 = 1% block.
- Reference stat (1.00): Strength for Retribution and Protection threat, Stamina for Protection survival, spell damage and healing for Holy.

| Spec | Talents | Measure | Base value |
| --- | --- | --- | --- |
| Retribution | 050050002-503-05233011201301351 (wowsims Unsealed Wrath) | Damage each sec | 974 |
| Holy Shock Retribution | 05025210221001--0523330110130035 (wowsims Holy Shock) | Damage each sec | 944 |
| Protection, threat | 050050002-05302102213301531-502 (wowsims default) | Threat each sec | 1,434 |
| Protection, survival | 050050002-05302102213301531-502 (wowsims default) | Damage taken each sec (7,276 health, 16.5 health for each Stamina) | 291 |
| Protection, threat, Balanced BiS | -05302102313501531-50233000201 (wowsims default of 7 December, Balanced BiS gear, raid boss with 6,260 base damage) | Threat each sec | 1,783 |
| Protection, survival, Balanced BiS | -05302102313501531-50233000201 (same run) | Damage taken each sec (7,936 health) | 780 |
| Holy | 55320015022101251-503020005001 | Healing each sec (Oath of Light on the target, Holy Light rank 9, Divine Favor on cooldown, mana empty at 113 sec) | 520 |

## Weights

| Stat | Retribution | Holy Shock Retribution | Protection, threat | Protection, survival | Protection, threat, Balanced BiS | Protection, survival, Balanced BiS | Holy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Strength | 1.00 | 1.00 | 1.00 | 0.02 | 1.00 |  |  |
| Agility | 0.78 | 0.76 | 0.65 | 0.46 | 0.63 | 0.48 |  |
| Stamina |  |  |  | 1.00 |  | 1.00 |  |
| Intellect | 0.62 | 0.68 |  |  |  |  | 4.21 |
| Spirit |  |  |  |  |  |  | 2.59 |
| Attack power | 0.41 | 0.41 | 0.41 |  | 0.45 |  |  |
| Spell damage | 0.80 | 0.92 | 1.98 |  | 1.95 |  | 1.00 |
| Holy damage | 0.65 | 0.77 | 1.98 |  | 1.95 |  |  |
| MP5 |  |  |  |  |  |  | 5.68 |
| Hit (1%) | 16.91 | 28.61 | 42.90 | 0.56 | 43.74 | 0.23 |  |
| Crit (1%) | 15.71 | 16.84 | 22.35 | 0.31 | 22.01 | 0.18 | 45.74 |
| Haste (1%) | 9.47 | 9.08 | 10.16 | 0.80 | 13.83 | 0.18 | 4.19 |
| Expertise (1%) | 22.46 | 19.88 | 42.90 | 2.75 | 44.32 | 2.55 |  |
| Weapon DPS | 5.83 | 5.84 | 5.77 |  | 5.82 |  |  |
| Armor |  |  |  | 0.04 |  | 0.04 |  |
| Defense |  |  |  | 1.01 |  | 1.05 |  |
| Dodge (1%) |  |  |  | 6.62 |  | 7.00 |  |
| Parry (1%) |  |  |  | 6.64 |  | 6.97 |  |
| Block (1%) |  |  | 7.69 | 0.46 | 6.79 | 0.22 |  |
| Block value |  |  |  | 0.46 |  | 0.19 |  |

- Retribution, Holy Shock Retribution and Protection with Balanced BiS gear: the gear is at the hit cap. The hit weight is the value below the cap. Above the cap, hit is worth 3.73 (Retribution), 4.60 (Holy Shock Retribution) and 15.39 (Protection threat, Balanced BiS).
- Protection, threat: 1 weapon DPS has the threat of 2.9 spell damage with pre-raid gear, and 3.0 with Balanced BiS gear.
- Protection with Balanced BiS gear comes from wowsims master of 8 December 2026 (commit 9d41fb0). Use it when your gear is near the Balanced BiS list. Use the first Protection columns when you level or at a fresh level 60.
- Holy: Oath of Light adds a fixed amount to each Holy Light. On a target without your Oath of Light, the weights are Intellect 3.15, Spirit 1.92, MP5 4.22, crit 34.65 and haste 3.55 (spell damage = 1.00).
- An empty cell is a stat with a value near 0, or a stat with no effect on that measure.
