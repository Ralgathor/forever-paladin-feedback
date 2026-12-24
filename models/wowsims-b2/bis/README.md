# Pre-raid BiS and raid BiS sets (11 December 2026)

This folder has two sets for each spec: a pre-raid BiS set and a raid BiS set. The sets show the progression from fresh level 60 to the raids of Forever phase 1. The raids opened on 9 December 2026: Barrow Deeps (10 players), Hyjal Summit (20 players) and Onyxia's Lair (40 players).

All runs use wowsims Forever master commit `694f13b39` (10 December 2026). This commit has the raid loot and the Tier 1 token gear. Earlier commits do not have the raid loot. The pages `sets/preraid-*.html` and `sets/raid-*.html` open the sets in wowsims: https://ralgathor.github.io/forever-paladin-feedback/sets/

## Why new sets

The item pool sets of 28 and 29 November have pieces of the crafted class sets of Forever (Justice, Glory, Grovekeeper, Manaflare, Demonheart). These pieces break the pool rule "no raid source":

- The recipes need Malleable Essence of Nature. Players disenchant raid gear for this material (beta datamine of Icy Veins, and raid guides of 10 December).
- All 72 crafted pieces are in one equip limit group (limitCategory 708, wowsims data). The datamine gives a limit of 1 piece at the start of Forever, and 2 with the Guardians of Hyjal reputation. The old sets have 2 to 4 pieces.
- The old Retribution and Shockadin sets have two Initiate's Signets. The signets are in one equip limit group (710).

**New survival sets for the Protection Paladin (24 December 2026).** `preraid/set_prot_surv.json` and `raid/set_prot_surv.json` come from a new search with a threat floor, the BS2 talents and corrected item pools. See [threat_floor/README.md](threat_floor/README.md). The rules and tables below are those of 11 December.

## Rules

Both pools keep the rules of `../matched_gear/README.md` (item pool) and `../tank_gear/README.md` (tank sets), with these changes.

**Both pools**

- No crafted class set piece (limitCategory 708).
- One item of each equip limit group (limitCategory), for example one Initiate's or Warden's Signet. `lim_clash` in `../matched_gear/opt.py` applies this rule in all searches. The real limit of group 710 is not known. The searches use 1.
- No item that needs a profession (requiredProfession), and not Arcanite Dragonling (Engineering). Since commit `694f13b39`, wowsims gives the Dragonling guardian its damage. It gives the Warlock +12% in a 2 min fight, with a cooldown of 1 h.

**Pre-raid pool (`POOL=preraid`, the default)**

- The item pool rules of 28 November: item level 63 or lower, no raid or world boss drops, no Revered or Exalted reputation items, no PvP items.
- The reissued dungeon sets of Forever (Soulforge, Heroism, Feralheart, Sorcerer's, Darkmantle) stay in the pool. wowsims lists them as reissued dungeon sets (`ReissuedDungeonSets` in `tools/database/overrides.go`).

**Raid pool (`POOL=raid`)**

- All items of the pre-raid pool.
- The raid loot of Barrow Deeps and Hyjal Summit. The wowsims data has no source for this loot. The rule takes the epic items of item level 64 or 65 with no source and a Forever item id (270000 or higher), and Eskhandar's Left Claw and Eskhandar's Pelt (Barrow Deeps).
- The Tier 1 token gear (item level 65, 6 pieces for each set, no equip limit).
- The Onyxia's Lair drops of the wowsims data.
- Crafted gear, vendor items and Revered or Exalted reputation items of item level 64 or 65.
- Not the items of item level 66 or higher. The wowsims data gives no source for them.
- Not the Classic raids (Molten Core, Blackwing Lair, Zul'Gurub, Ahn'Qiraj, Naxxramas) and no PvP items.

The enchants and consumables do not change: `../tank_gear/enchants_*.json` and `../matched_gear/enchants_fair.json`, with the same full buffs.

## Steps

1. `../round/setup.sh <clone> 694f13b39`.
2. Pre-raid: the searches of `../round/searches.sh` (full mode, `SCREEN=250`), from the sets of 28 and 29 November. Each set first drops the items outside the pool. The open search (`search_open.py`) puts the pool item with the best tank stat sum in each empty slot. The damage search (`main.py`) fills each empty slot with the best item of the stat values. Then the tank set bonus search runs. A set bonus goes in only with a score 0.5% better. The Shockadin set (SB1) keeps its items: only the second Initiate's Signet changes (Songstone of Ironforge).
3. Raid: the same searches with `POOL=raid`, from the pre-raid sets. No Shockadin raid set.
4. `drive.sh <copy of models/wowsims-b2> <preraid|raid> [tank,shock,dps]` runs the searches of steps 2 and 3 in a copy of this folder. The Shockadin step of `drive.sh` runs a full open search: do not use it for SB1 (step 2).
5. Final values (`finals.sh <copy> [shock]`): `enchants_consumables.py` and `solo.py` (damage, 10,000 iterations, 2 min), the tank tests with `FEEDBACK_DUR=180` and the full threat consumables. `zzlink` and `zzsets` make the links. `make_pages.py` writes the pages.

The damage search does not put one unique item in both hands (11 December 2026). Before, the Combat Rogue sets of 18 November and later had two Felstriker. The pre-raid Rogue set now has Felstriker and Bonescraper.

The logs are in `preraid/logs/` and `raid/logs/`. The links are in `*/dps_links.json` and `*/tank_links.json`.

## Damage (enchants and consumables, level 63 boss, 2 min)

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

## Tanks (level 63 boss, 3 min, full threat consumables)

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
