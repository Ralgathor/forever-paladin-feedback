# Paladin stat weights for Sixty Upgrades (WoW Forever, live)

Made on 24 November 2026 with wowsims Forever (commit 23dd537 of 24 November 2026). This commit follows the live version of 4 November 2026 (client build 1.60.1.70755). No proposals are included: these are the live talents.

The weights of 5 December 2026 (game build 1.60.1.71309, class hotfixes of 4 December) replace this set. See the [README](../README.md) of the folder above.

## How to import

**Option A, a JSON file (Set > Import).** Open your character set on sixtyupgrades.com in the Forever season, click Import, paste the content of one file (or of `paladin-all-specs.json` for all five), keep only the "EPs" box checked, and confirm. This writes the EP list of that set.

**Option B, a link (adds one new EP without touching the others).** Open the link while logged in. Pick the character, the set, then "Save as New Point".

| Spec | File | Import link |
| --- | --- | --- |
| Retribution, DPS | `paladin-retribution.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Ret+Paladin+DPS+%28Forever+live%29&strength=1.0&agility=0.68&intellect=0.58&attackPower=0.41&spellDamage=0.78&holyDamage=0.64&hit=19.14&crit=13.28&haste=12.17&expertise=20.31&dps=5.87) |
| Holy Shock Retribution, DPS | `paladin-retribution-holy-shock.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Holy+Shock+Ret+DPS+%28Forever+live%29&strength=1.0&agility=1.02&intellect=1.18&attackPower=0.41&spellDamage=1.67&holyDamage=1.44&hit=31.82&crit=22.55&haste=14.88&expertise=18.82&dps=5.4) |
| Protection, threat | `paladin-protection-threat.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Prot+Paladin+threat+%28Forever+live%29&strength=1.0&agility=0.71&attackPower=0.41&spellDamage=2.18&holyDamage=2.18&hit=47.22&crit=22.56&haste=14.76&expertise=47.0&dps=5.77&block=8.33) |
| Protection, survival | `paladin-protection-survival.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Prot+Paladin+survival+%28Forever+live%29&strength=0.02&agility=0.51&stamina=1.0&hit=0.39&crit=0.21&haste=0.83&expertise=2.83&armor=0.04&defense=1.13&dodge=7.48&parry=7.42&block=0.61&blockValue=0.49) |
| Holy, healing | `paladin-holy.json` | [link](https://sixtyupgrades.com/forever/ep/import?name=Holy+Paladin+healing+%28Forever+live%29&intellect=3.15&spirit=1.92&spellDamage=1.0&mp5=4.22&crit=34.65&haste=3.55) |

`paladin-statweights.csv` has all weights in one table, to read or compare.

## Units

Sixty Upgrades shows Forever hit, critical strike, haste, expertise, dodge, parry and block in percent. The weights use the same units: **the value is for +1%**, not for 1 rating point. wowsims conversions: 10 rating = 1% hit, haste or expertise; 14 rating = 1% crit; 12 = 1% dodge; 15 = 1% parry; 5 = 1% block. Weapon DPS uses the Sixty Upgrades key `dps`.

## Setup of each spec

All runs: wowsims Forever spec presets (level 60 pre-raid blue gear from dungeons, quests, reputations and crafting; the presets say "a placeholder until the Phase 1 gear is known"), full raid buffs and debuffs, 3 min single-target fight against a level 63 boss, 20,000 iterations, central differences with the same random seed. Step sizes: +-40 primary stats and spell damage, +-80 attack power, +-2% for the percent stats, +-10 MP5, +-5 weapon DPS, +-300 armor.

- **Retribution**: wowsims default Unsealed Wrath build, talents 050250002-501-05233011201301351, default gear, default APL, Human. Base 880 DPS. Reference: Strength = 1.
  - The gear is at the melee hit cap. The hit weight is the value below the cap (loss of 2%). Above the cap, hit is worth 2.48 only. Expertise has no cap in this range.
- **Holy Shock Retribution**: wowsims Holy Shock build, talents 05025210221001--0523330110130035, Holy Shock gear and APL. Base 784 DPS. Strength = 1. Hit is not capped for this build (the spell hit cap is higher).
- **Protection, threat**: wowsims default Protection build, talents 050050002-05302102213301531-502, default gear, APL and healing model, Human. Base 1186 threat per sec. Strength = 1. Defensive stats are left out (dodge and parry lower the threat a little in the sim).
- **Protection, survival**: same run, damage taken per sec (base 308). Each stat is converted to Stamina by effective health: 1% less damage taken has the same value as 1% more health (5451 health, 11 health for each Stamina). Stamina = 1. Crushing blows, block and avoidance are all in the sim result.
- **Holy, healing**: wowsims Holy talents 55320015022101251-503020005001, Holy default gear, Flask of Distilled Wisdom, Human. Plan: Holy Light rank 9 with Divine Favor on cooldown, heals on self, no overhealing. Base 395 healing per sec; the mana runs out at 112 sec, so Intellect, MP5 and Spirit are strong. The critical heal value is the one in wowsims for the live version. Reference: spell damage and healing = 1.

## Notes

- Holy: the weight is on `spellDamage` ("Increases damage and healing done by magical spells"), not on `healing`. Sixty Upgrades adds the healing of a "+healing" item to `spellDamage` before it computes the EP (code of the site), so this key catches both item types. +1 healing power and +1 damage and healing gave the same result in the sim (1.0).
- Retribution and Protection: `spellDamage` holds the value of damage and healing items, `holyDamage` the value of holy damage items. Healing-only items count a little too high for these specs.
- Stats near 0 (Spirit and MP5 for Ret and Prot, Stamina for DPS) are left out.
- The sources (Go test, runner, converter, raw results) are in `source/`.
