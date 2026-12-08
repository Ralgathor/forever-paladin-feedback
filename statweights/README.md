# Paladin stat weights for Sixty Upgrades (WoW Forever, live)

Made on 5 December 2026 with wowsims Forever (commit acf2abe of 5 December 2026). This commit follows game build 1.60.1.71309 with the class hotfixes of 4 December 2026. No proposals are included: these are the live talents.

The weights of 24 November 2026 (wowsims commit 23dd537, client build 1.60.1.70755) are in `24-november/`.

## How to import

**Option A, a JSON file (Set > Import).** Open your character set on sixtyupgrades.com in the Forever season, click Import, paste the content of one file (or of `paladin-all-specs.json` for all seven), keep only the "EPs" box checked, and confirm. This writes the EP list of that set.

**Option B, a link (adds one new EP without a change to the others).** Open the link while you are logged in. Pick the character, the set, then "Save as New Point". The names end with "(Forever 4 Dec)", so you can keep the old "(Forever live)" points next to them or delete them.

| Spec | File | Import link |
| --- | --- | --- |
| Retribution, DPS | `paladin-retribution.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Ret+Paladin+DPS+%28Forever+4+Dec%29&strength=1.0&agility=0.78&intellect=0.62&attackPower=0.41&spellDamage=0.8&holyDamage=0.65&hit=16.91&crit=15.71&haste=9.47&expertise=22.46&dps=5.83) |
| Holy Shock Retribution, DPS | `paladin-retribution-holy-shock.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Holy+Shock+Ret+DPS+%28Forever+4+Dec%29&strength=1.0&agility=0.76&intellect=0.68&attackPower=0.41&spellDamage=0.92&holyDamage=0.77&hit=28.61&crit=16.84&haste=9.08&expertise=19.88&dps=5.84) |
| Protection, threat | `paladin-protection-threat.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Prot+Paladin+threat+%28Forever+4+Dec%29&strength=1.0&agility=0.65&attackPower=0.41&spellDamage=1.98&holyDamage=1.98&hit=42.9&crit=22.35&haste=10.16&expertise=42.9&dps=5.77&block=7.69) |
| Protection, survival | `paladin-protection-survival.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Prot+Paladin+survival+%28Forever+4+Dec%29&strength=0.02&agility=0.46&stamina=1.0&hit=0.56&crit=0.31&haste=0.8&expertise=2.75&armor=0.04&defense=1.01&dodge=6.62&parry=6.64&block=0.46&blockValue=0.46) |
| Protection, threat, Balanced BiS gear | `paladin-protection-bis-threat.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Prot+Paladin+threat+BiS+%28Forever+4+Dec%29&strength=1.0&agility=0.63&attackPower=0.45&spellDamage=1.95&holyDamage=1.95&hit=43.74&crit=22.01&haste=13.83&expertise=44.32&dps=5.82&block=6.79) |
| Protection, survival, Balanced BiS gear | `paladin-protection-bis-survival.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Prot+Paladin+survival+BiS+%28Forever+4+Dec%29&agility=0.48&stamina=1.0&hit=0.23&crit=0.18&haste=0.18&expertise=2.55&armor=0.04&defense=1.05&dodge=7.0&parry=6.97&block=0.22&blockValue=0.19) |
| Holy, healing | `paladin-holy.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Holy+Paladin+healing+%28Forever+4+Dec%29&intellect=4.21&spirit=2.59&spellDamage=1.0&mp5=5.68&crit=45.74&haste=4.19) |

`paladin-statweights.csv` has all weights in one table, to read or compare. [stat-weights.md](stat-weights.md) gives the same weights as a plain table, with no import links.

## Units

Sixty Upgrades shows Forever hit, critical strike, haste, expertise, dodge, parry and block in percent. The weights use the same units: **the value is for +1%**, not for 1 rating point. wowsims conversions: 10 rating = 1% hit, haste or expertise; 14 rating = 1% crit; 12 = 1% dodge; 15 = 1% parry; 5 = 1% block. Weapon DPS uses the Sixty Upgrades key `dps`.

## Setup of each spec

All runs: wowsims Forever spec presets (level 60 pre-raid blue gear), full raid buffs and debuffs, 3 min single-target fight against a level 63 boss, 20,000 iterations, central differences with the same random seed. Step sizes: +-40 primary stats and spell damage, +-80 attack power, +-2% for the percent stats, +-10 MP5, +-5 weapon DPS, +-300 armor. This is the method of 24 November.

- **Retribution**: wowsims default Unsealed Wrath build. wowsims changed this build after 24 November: talents 050050002-503-05233011201301351 (before: 050250002-501-05233011201301351), new gear, new APL and new consumables. Human. Base 974 DPS (24 November: 880). Reference: Strength = 1.
  - The gear is at the melee hit cap. The hit weight is the value below the cap (loss of 2%). Above the cap, hit is worth 3.73 only.
- **Holy Shock Retribution**: wowsims Holy Shock build, talents 05025210221001--0523330110130035, Holy Shock gear and APL (wowsims changed both after 24 November). Base 944 DPS (24 November: 784). Strength = 1. The new gear is at the hit cap: the hit weight is the value below the cap, and above the cap hit is worth 4.6 only.
- **Protection, threat**: wowsims default Protection build, talents 050050002-05302102213301531-502, default gear, APL and healing model, Human. Base 1434 threat per sec (24 November: 1186). Strength = 1. Defensive stats are not included (dodge and parry decrease the threat a little in the sim).
- **Protection, survival**: same run, damage taken per sec (base 291, 24 November: 308). Each stat is converted to Stamina by effective health: 1% less damage taken has the same value as 1% more health (7276 health, 16.5 health for each Stamina). Stamina = 1. Crushing blows, block and avoidance are all in the sim result.
- **Protection, Balanced BiS gear**: wowsims Forever master of 8 December 2026 (commit 9d41fb0, hotfix push 114836, no Paladin spell change against acf2abe). Default build of 7 December: talents -05302102313501531-50233000201, Balanced BiS gear (dungeon, quest and crafted items, no raid items), APL of the default build, Human. Raid boss with 6,260 base melee damage (before: 2,601), and the tank healing model that wowsims uses for all tanks (985 healing per sec). Base 1783 threat per sec and 780 damage taken per sec, 7936 health. Threat: Strength = 1. Survival: Stamina = 1, same conversion as above.
  - The gear is at the melee hit cap. The hit weight is the value below the cap. Above the cap, hit is worth 15.39 only.
  - Use this set when your gear is near the Balanced BiS list. Use the first Protection set when you level or at a fresh level 60.
- **Holy, healing**: wowsims Holy talents 55320015022101251-503020005001, Holy default gear, Flask of Distilled Wisdom, Human. Plan: Oath of Light on the healed target before the pull, then Holy Light rank 9 with Divine Favor on cooldown, heals on self, no overhealing. Base 520 healing per sec. The mana is empty at 113 sec, so Intellect, MP5 and Spirit are strong. Reference: spell damage and healing = 1.
  - Change of method: the plan of 24 November did not cast Oath of Light. Without Oath of Light, the build of 4 December gives the same result as on 24 November (395 healing per sec, same weights). With Oath of Light, the build of 24 November gives 478 healing per sec. The raised Oath of Light adds the rest (see the table below).
  - Holy Shock on cooldown decreases the healing in this plan (465 against 520 healing per sec): it uses mana that Holy Light with Oath of Light uses better. Thus the +20% to the Holy Shock heal does not change these weights.

## What changed against 24 November

| Stat | Prot threat, 24 Nov | Prot threat, 4 Dec | Prot survival, 24 Nov | Prot survival, 4 Dec | Holy, 24 Nov | Holy, 24 Nov build with Oath | Holy, 4 Dec |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Spell damage | 2.18 | 1.98 | | | 1.0 | 1.0 | 1.0 |
| Weapon DPS | 5.77 | 5.77 | | | | | |
| Hit | 47.22 | 42.9 | 0.39 | 0.56 | | | |
| Expertise | 47.0 | 42.9 | 2.83 | 2.75 | | | |
| Crit | 22.56 | 22.35 | 0.21 | 0.31 | 34.65 | 41.98 | 45.74 |
| Haste | 14.76 | 10.16 | 0.83 | 0.8 | 3.55 | 3.89 | 4.19 |
| Agility | 0.71 | 0.65 | 0.51 | 0.46 | | | |
| Block | 8.33 | 7.69 | 0.61 | 0.46 | | | |
| Defense | | | 1.13 | 1.01 | | | |
| Dodge | | | 7.48 | 6.62 | | | |
| Parry | | | 7.42 | 6.64 | | | |
| Intellect | | | | | 3.15 | 3.87 | 4.21 |
| Spirit | | | | | 1.92 | 2.37 | 2.59 |
| MP5 | | | | | 4.22 | 5.21 | 5.68 |

- Protection, threat: 1 weapon DPS has the threat of 2.9 spell damage (24 November: 2.6). The cuts to Seal of Fury, Judgement of Fury and Holy Shield decrease the spell damage weight by 9%. Righteous Fury at 80% increases all threat, so the threat of each stat increases in absolute value. A probable cause of the lower haste weight is the new wowsims reaction time of 150–350 ms (before: 100 ms).
- Protection, survival: Stamina now gives 15 health for each point (wowsims change after 24 November). Thus Stamina has a higher value, and the avoidance weights against Stamina decrease by 11%.
- Retribution: the new wowsims build, gear and APL cause most of the change. Crit and expertise increase, haste and hit decrease. Weapon DPS stays at 5.8.
- Holy Shock Retribution: the new gear is at the hit cap and has more spell damage. Thus Intellect, spell damage and crit decrease.

## Notes

- Protection, two gear levels: the threat weights are almost the same (1 weapon DPS = 3.0 spell damage with Balanced BiS gear, 2.9 with pre-raid gear). Against the harder boss, block and block value have less than half of their pre-raid value for survival. Haste has more value for threat (13.83 against 10.16).

- Holy: the weight is on `spellDamage` ("Increases damage and healing done by magical spells"), not on `healing`. Sixty Upgrades adds the healing of a "+healing" item to `spellDamage` before it calculates the EP (code of the site), so this key catches both item types. +1 healing power and +1 damage and healing gave the same result in the sim (1.0).
- Holy: Oath of Light adds a fixed amount to each Holy Light. Thus spell damage has a lower share of each heal, and the other stats increase against spell damage. When you heal a target without your Oath of Light, use the weights of `24-november/paladin-holy.json`.
- Retribution and Protection: `spellDamage` holds the value of damage and healing items, `holyDamage` the value of holy damage items. Healing-only items count a little too high for these specs.
- Stats near 0 (Spirit and MP5 for Ret and Prot, Stamina for DPS) are not included.
- The sources (Go test, runner, converter, raw results) are in `source/`. `source/holy_without_oath.json` and `source/holy_oath_24-november-build.json` are the two Holy checks.
