# Pre-raid BiS and raid BiS sets (24 December 2026)

This folder has two sets for each spec: a pre-raid BiS set and a raid BiS set. The sets show the progression from fresh level 60 to the raids of Forever phase 1. The raids opened on 9 December 2026: Barrow Deeps (10 players), Hyjal Summit (20 players) and Onyxia's Lair (40 players).

The sets of 24 December use wowsims Forever master commit `a42b7bb5e` (23 December 2026). The Shockadin set and the tables of 11 December use commit `694f13b39` (10 December 2026). The pages `sets/preraid-*.html` and `sets/raid-*.html` open the sets in wowsims: https://ralgathor.github.io/forever-paladin-feedback/sets/

## Why new sets

The item pool sets of 28 and 29 November have pieces of the crafted class sets of Forever (Justice, Glory, Grovekeeper, Manaflare, Demonheart). These pieces break the pool rule "no raid source":

- The recipes need Malleable Essence of Nature. Players disenchant raid gear for this material (beta datamine of Icy Veins, and raid guides of 10 December).
- All 72 crafted pieces are in one equip limit group (limitCategory 708, wowsims data). The datamine gives a limit of 1 piece at the start of Forever, and 2 with the Guardians of Hyjal reputation. The old sets have 2 to 4 pieces.
- The old Retribution and Shockadin sets have two Initiate's Signets. The signets are in one equip limit group (710).

## New sets of 24 December 2026

All sets of `preraid/` and `raid/` come from new searches, except the Shockadin set. They use wowsims Forever master `a42b7bb5e` (23 December 2026) and the corrected item pools of [threat_floor/README.md](threat_floor/README.md). The searches of 11 December did not have the raid loot of item level 68 or higher. They also did not have the available items of patch 1.6 or later. The Protection Paladin sets now use the talents of BS2 (`../../../builds/protection.md`).

The "old" columns are the sets of 11 December on the same commit, with the same talents, enchants and consumables.

**Damage (enchants and consumables, level 63 boss, 2 min, 10,000 iterations)**

| Spec | Pre-raid, old | Pre-raid, new | Raid, old | Raid, new | New raid set against old |
| --- | --- | --- | --- | --- | --- |
| Fury Warrior | 967.4 | 992.8 | 1,072.3 | 1,148.9 | +7.1% |
| Combat Rogue | 1,093.8 | 1,113.5 | 1,162.6 | 1,246.1 | +7.2% |
| Hunter | 835.6 | 843.0 | 934.4 | 982.1 | +5.1% |
| Fire Mage | 959.2 | 971.7 | 1,057.5 | 1,106.5 | +4.6% |
| Demonology Warlock | 1,009.2 | 1,020.4 | 1,127.3 | 1,199.6 | +6.4% |
| Pure average | 973.0 | 988.3 | 1,070.8 | 1,136.6 | +6.1% |
| Retribution (live) | 909.2 | 923.8 | 1,012.6 | 1,077.1 | +6.4% |

- **Retribution.** The live Paladin has 93.5% of the pure average with the pre-raid sets and 94.8% with the raid sets.
- **Raid gear.** The pure average increases by 15% from the pre-raid sets to the raid sets.

**Tanks (level 63 boss, 3 min)**

| Set | Pre-raid: threat per sec, old → new | Damage taken per sec, old → new | Raid: threat per sec, old → new | Damage taken per sec, old → new |
| --- | --- | --- | --- | --- |
| Protection Paladin, threat | 1,632.5 → 1,566.1 | 239.2 → 219.0 | 1,628.0 → 1,639.3 | 174.6 → 151.6 |
| Protection Warrior, threat | 1,850.3 → 1,865.0 | 326.5 → 329.9 | 2,168.6 → 2,086.1 | 268.0 → 245.4 |
| Bear Druid, threat | 1,987.0 → 1,993.1 | 329.8 → 333.9 | 2,471.4 → 2,580.4 | 345.1 → 333.1 |
| Protection Paladin, survival | 1,480.0 → 1,429.7 | 180.9 → 173.4 | 1,439.6 → 1,612.2 | 145.1 → 128.0 |
| Protection Warrior, survival | 1,563.1 → 1,605.9 | 262.5 → 265.7 | 1,832.3 → 1,811.3 | 216.1 → 200.2 |
| Bear Druid, survival | 1,863.0 → 1,896.7 | 291.0 → 299.3 | 2,150.5 → 2,071.5 | 281.0 → 274.7 |

- **Protection Paladin, raid.** The new survival set has almost the threat of the threat set (1,612 and 1,639) and 16% less damage taken. Thus, use the survival set.
- **Sageblade.** Both threat sets of the Protection Paladin use this expensive craft. The survival sets do not use it.
- **Threat sets.** The score of the threat search also counts damage taken and TMI. Thus, a new threat set can have less threat than the old set and much less damage taken.
- **Against the Warrior and the Druid.** These values compare the threat sets. Pre-raid, the live Paladin has 84% of the Warrior threat and 79% of the Druid threat. In raid gear, it has 79% and 64%.
- **Howling Hide.** The survival sets of the Warrior and the Druid (raid), and both pre-raid Warrior sets, use this cloak. The simulation adds its effect (−60 attack power) to Demoralizing Roar. A test in the game must confirm this.

**Items with no known source.** Two raid sets use an epic item that has no source in the wowsims data: Quel'Shalla, the Perfect Darkness (Fury Warrior) and Doomwarden Spaulders (Bear Druid, threat). wowsims gives them phase 1 (available now). The raid pool has 9 items of this type.

**Limit.** The damage, Warrior, Druid and threat searches change one slot at a time (and the set bonuses of the tanks). Thus, a combination of items can be better than these sets.

**Steps.** `../round/setup.sh <clone> a42b7bb5e`, then `drive.sh <copy> <preraid|raid>` and `finals.sh <copy>`. The Protection Paladin survival sets come from `threat_floor/search_floor.py`. The raid threat search of the Druid stopped in pass 2 and started again from its last set (`raid/logs/log1_bear.txt`, then `log_bear.txt`). The Shockadin set keeps its old items: the Shockadin test does not build on this commit.

## Rules

Both pools keep the rules of `../matched_gear/README.md` (item pool) and `../tank_gear/README.md` (tank sets), with these changes.

**Both pools**

- No crafted class set piece (limitCategory 708).
- One item of each equip limit group (limitCategory), for example one Initiate's or Warden's Signet. `lim_clash` in `../matched_gear/opt.py` applies this rule in all searches. The real limit of group 710 is not known. The searches use 1.
- No item that needs a profession (requiredProfession), and not Arcanite Dragonling (Engineering). Since commit `694f13b39`, wowsims gives the Dragonling guardian its damage. It gives the Warlock +12% in a 2 min fight, with a cooldown of 1 h.

**Pre-raid pool (`POOL=preraid`, the default)**

- The item pool rules of 28 November: item level 63 or lower, no raid or world boss drops, no Revered or Exalted reputation items, no PvP items.
- Since 24 December: the available items of patch 1.6 or later (item ids 19000 to 23999), to item level 65.
- The reissued dungeon sets of Forever (Soulforge, Heroism, Feralheart, Sorcerer's, Darkmantle) stay in the pool. wowsims lists them as reissued dungeon sets (`ReissuedDungeonSets` in `tools/database/overrides.go`).

**Raid pool (`POOL=raid`)**

- All items of the pre-raid pool.
- The raid loot of Barrow Deeps, Hyjal Summit and Onyxia's Lair, from the raid sources of the wowsims data (item level 64 to 75).
- The epic Forever items with no source, of item level 64 to 75 (item id 270000 or higher).
- The Tier 1 token gear (item level 70 to 72, no equip limit).
- Crafted gear, vendor items and Revered or Exalted reputation items of item level 64 to 66.
- No other items of item level 67 or higher.
- Not the Classic raids (Molten Core, Blackwing Lair, Zul'Gurub, Ahn'Qiraj, Naxxramas) and no PvP items.

The enchants and consumables do not change: `../tank_gear/enchants_*.json` and `../matched_gear/enchants_fair.json`, with the same full buffs.

## Steps (11 December)

1. `../round/setup.sh <clone> 694f13b39`.
2. Pre-raid: the searches of `../round/searches.sh` (full mode, `SCREEN=250`), from the sets of 28 and 29 November. Each set first drops the items outside the pool. The open search (`search_open.py`) puts the pool item with the best tank stat sum in each empty slot. The damage search (`main.py`) fills each empty slot with the best item of the stat values. Then the tank set bonus search runs. A set bonus goes in only with a score 0.5% better. The Shockadin set (SB1) keeps its items: only the second Initiate's Signet changes (Songstone of Ironforge).
3. Raid: the same searches with `POOL=raid`, from the pre-raid sets. No Shockadin raid set.
4. `drive.sh <copy of models/wowsims-b2> <preraid|raid> [tank,shock,dps]` runs the searches of steps 2 and 3 in a copy of this folder. The Shockadin step of `drive.sh` runs a full open search: do not use it for SB1 (step 2).
5. Final values (`finals.sh <copy> [shock]`): `enchants_consumables.py` and `solo.py` (damage, 10,000 iterations, 2 min), the tank tests with `FEEDBACK_DUR=180` and the full threat consumables. `zzlink` and `zzsets` make the links. `make_pages.py` writes the pages.

The damage search does not put one unique item in both hands (11 December 2026). Before, the Combat Rogue sets of 18 November and later had two Felstriker. The pre-raid Rogue set now has Felstriker and Bonescraper.

The logs are in `preraid/logs/` and `raid/logs/`. The links are in `*/dps_links.json` and `*/tank_links.json`.

## Damage, sets of 11 December (enchants and consumables, level 63 boss, 2 min)

| Spec | Pre-raid BiS | Raid BiS | Raid against pre-raid |
| --- | --- | --- | --- |
| Fury Warrior | 967.7 | 1,030.1 | +6.4% |
| Combat Rogue | 1,115.3 | 1,158.8 | +3.9% |
| Hunter | 843.2 | 910.6 | +8.0% |
| Fire Mage | 926.3 | 1,013.4 | +9.4% |
| Demonology Warlock | 999.2 | 1,075.7 | +7.7% |
| Pure average | 970.3 | 1,037.7 | +6.9% |
| Retribution (live) | 927.2 (95.6%) | 997.6 (96.1%) | +7.6% |
| Shockadin (SB1, 3 min) | 849.5 | – | |

The raid search of the Rogue keeps many pre-raid items (average item level 61.0, the other specs 62.8 to 63.7). The search tests the 15 best items of each slot for the stat values, and 3 passes at most. A wider search can give the Rogue more.

## Tanks, sets of 11 December (level 63 boss, 3 min, full threat consumables)

| Set | Pre-raid BiS: threat per sec | Damage taken per sec | Raid BiS: threat per sec | Damage taken per sec |
| --- | --- | --- | --- | --- |
| Protection Paladin, threat | 1,655.6 | 243.7 | 1,642.3 | 184.5 |
| Protection Warrior, threat | 1,842.3 | 305.8 | 2,137.2 | 262.7 |
| Bear Druid, threat | 1,853.6 | 276.7 | 2,265.0 | 286.0 |
| Protection Paladin, survival | 1,489.4 | 176.8 | 1,404.2 | 141.1 |
| Protection Warrior, survival | 1,538.7 | 244.8 | 1,795.6 | 210.2 |
| Bear Druid, survival | 1,689.9 | 234.2 | 1,974.2 | 230.6 |

- **Pre-raid.** The live Paladin has 89.9% of the Warrior threat and 89.3% of the Druid threat.
- **Raid.** The live Paladin has 76.8% of the Warrior threat and 72.5% of the Druid threat. The Paladin raid set has 4 pieces of Justice Battleplate. It takes 24% less damage than the pre-raid set, but its threat does not increase. The Warrior gains 16% threat and the Druid 22%.

**Old sets on the same commit.** Without the crafted pieces, the pre-raid sets lose threat against the sets of 28 and 29 November. Protection Paladin: −6.5% (1,771.0 → 1,655.6), survival −4.2%. Protection Warrior: −7.7% (1,996.7 → 1,842.3), survival −5.0%. Bear Druid: −4.3% (1,937.2 → 1,853.6), survival −5.3%. The damage specs: Retribution 943.6 (commit dc09e002f0) → 927.2, pure average 962.4 → 970.3. These damage values come from two commits.

## Not in this folder

The tables of `proposals/` and `builds/` still use the item pool sets of 28 and 29 November. A full round with the pre-raid BiS sets changes these tables.
