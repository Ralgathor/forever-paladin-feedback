# Protection Paladin survival sets with a threat floor (24 December 2026)

The survival score of `../../tank_gear/search_tank.py` gives 40% to threat. But more threat has no value when the tank already keeps the boss. This search uses a threat floor. It finds the set with the most survival, and the threat must stay above the floor.

All runs use wowsims Forever master `a42b7bb5e` (23 December 2026) and the talents of BS2 (`-05302102313501531-52233000001`, `builds/protection.md`). The earlier tank searches used the default talents of the wowsims test (`050050002-05302102213301531-502`). Fight: 3 min, one level 63 boss, full buffs, the enchants of `../../tank_gear/enchants_prot_surv.json` and the survival consumables.

## Results

The aggro loss uses the damage sets of 24 December (`../README.md`). The values come from runs of 2,000 iterations. The table of `../README.md` uses 3,000 iterations, thus its values are different by about 0.1%.

| Set | Threat per sec | Damage taken per sec | TMI | Aggro loss |
| --- | --- | --- | --- | --- |
| Pre-raid, 11 December | 1,478 | 180.8 | 13.4 | 2.8% |
| **Pre-raid, new** | 1,427 | 173.1 | 12.7 | 3.5% |
| Raid, 11 December | 1,438 | 145.6 | 6.7 | 8.6% |
| Raid, first set of 24 December | 1,459 | 126.7 | 5.6 | 7.2% |
| **Raid, new** | 1,611 | 128.1 | 5.7 | 4.3% |
| Raid, new, with Jang'thraze the Protector | 1,536 | 124.6 | 5.6 | 5.2% |
| Raid, new, with Sageblade | 1,639 | 130.8 | 5.7 | 2.6% |
| Raid, new, with Hand of Edward the Odd | 1,634 | 130.7 | 5.8 | 2.3% |

- **Pre-raid.** The set of the first search does not change. It has 4% less damage taken than the set of 11 December, for 3% less threat.
- **Pre-raid check.** The review tested all 192 combinations of the best other items for 7 slots. The sets with a clearly better score use Jang'thraze the Protector: 3% less damage taken, but an aggro loss of 5.3% to 5.6%. Thus, the set stays.
- **Pre-raid, epic world drops.** The pre-raid set has two rare epic world drops: Stockade Pauldrons and The Lion Horn of Stormwind. With Sentinel's Pauldrons (craft) and Mark of Tyranny (quest) in their place, the set has 1,422 threat per sec, 177.3 damage taken per sec and a TMI of 13.5. The aggro loss stays at 3.5%.
- **Raid.** The first set of 24 December does not have sufficient threat against the new raid damage sets. The new set has 10% more threat for 1% more damage taken.
- **Raid gear.** The new raid set uses a raid weapon (Amalgamation Splitter) and a raid cloak (Cloak of the Verdant Conclave). It does not use Howling Hide, because its effect on the boss needs a test in the game.
- **Weapons.** The searches do not use Hand of Edward the Odd (a rare world drop) or Sageblade (an expensive craft). They are upgrades for threat.

## Raid search

1. Two searches with a floor of 1,540 threat per sec: from the first set (`log_raid_a.txt`), and from the same set with Amalgamation Splitter (`log_raid_b.txt`).
2. All 128 combinations of the 7 slots that are different in the two results (1,000 iterations). One slot at a time does not find the best set, because the searches stop at different sets.
3. The aggro check of the 21 best combinations without Howling Hide. The new set is the all-raid set with the best survival and an aggro loss clearly below 5%.
4. A last search from the new set, with a floor of 1,590 (`log_raid.txt`). It finds only Talisman of Evasion for the neck: 2% less damage taken, but a higher TMI. The score is almost equal, thus the set keeps Oath of Elune.

Threat per sec alone is not sufficient. Two sets with about 1,550 threat per sec have an aggro loss of 4.0% and 6.2%. Bad starts and the spread between fights also count. Thus, always do the aggro check.

## Aggro loss

Aggro loss is the chance that one damage dealer takes the boss from the tank during the fight. The check uses one player of each spec: Fury Warrior, Combat Rogue, Hunter, Fire Mage, Demonology Warlock and Retribution.

- A damage dealer takes the boss with more than 110% (melee) or 130% (ranged) of the tank threat.
- The damage dealers start 3 sec after the tank. They do not use abilities that decrease threat.
- The pre-raid tank sets run against the pre-raid damage sets (`dps_jobs_preraid.json`).
- The raid tank sets run against the raid damage sets (`dps_jobs_raid.json`).
- The check makes 10,000 pairs from 2,000 tank fights and 2,000 fights of each spec. The error is about 0.5 points.
- The limit is 5%. The floor of the pre-raid search is 1,360 threat per sec.

A raid with more than one Warrior or Warlock has more risk.

## Item pool corrections

`../../matched_gear/opt.py` has three corrections:

- **Items of patch 1.6 or later (item ids 19000 to 23999).** The old rule removed all of them. Now an item stays if wowsims gives it phase 1, its source is known, and it is not a battleground reward. The pre-raid pool also accepts these items at item level 64 and 65.
- **Raid loot.** The hotfix of 22 December changed the raid loot from item level 64–65 to 68–75. The wowsims data now has its sources. The old rule stopped at item level 65, thus it lost this loot. The new rule uses the source.
- **Names of honor rank gear.** The old rule removed each item with a name such as "Commander" or "Champion". It also removed 18 items that are not PvP gear, for example Phantom Commander Cloak. Now these items stay. None of them improves the two new sets.

Items of phase 2 (not available or not known in wowsims) are out of both pools.

All sets of `../preraid/` and `../raid/` now use these pools, except the Shockadin set. The sets of `../../matched_gear/` and `../../tank_gear/` use the old pools.

## Files

| File | Content |
| --- | --- |
| search_floor.py | The search. Slot by slot, 3 passes at most, 1,000 iterations for each item (`ITERS=1000`) |
| log_preraid.txt | The last search of the pre-raid set. The start set comes from an earlier search with the old pool |
| log_raid.txt, log_raid_a.txt, log_raid_b.txt | The raid searches |
| zzburst_main.go | The threat of each damage spec, each 0.5 sec |
| aggro.py | The aggro check |
| dps_jobs_preraid.json, dps_jobs_raid.json | The damage sets of 24 December with the enchants of `enchants_fair.json` |

The tank threat curves come from `../../go/feedback_prot_test.go` with `FEEDBACK_BURST` and `FEEDBACK_BURSTDUMP=<file>`. The tank dump of the search comes from the same test with `FEEDBACK_DUMP`, `FEEDBACK_TALENTS`, `FEEDBACK_ENCHANTS` and `FEEDBACK_CONSUMES=fullsurv`.
