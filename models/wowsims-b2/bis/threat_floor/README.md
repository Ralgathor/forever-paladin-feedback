# Protection Paladin survival sets with a threat floor (24 December 2026)

The survival score of `../../tank_gear/search_tank.py` gives 40% to threat. But more threat has no value when the tank already keeps the boss. This search uses a threat floor. It finds the set with the most survival, and the threat must stay above the floor.

All runs use wowsims Forever master `a42b7bb5e` (23 December 2026) and the talents of BS2 (`-05302102313501531-52233000001`, `builds/protection.md`). The earlier tank searches used the default talents of the wowsims test (`050050002-05302102213301531-502`). Fight: 3 min, one level 63 boss, full buffs, the enchants of `../../tank_gear/enchants_prot_surv.json` and the survival consumables.

## Results

| Set | Threat per sec | Damage taken per sec | TMI | Aggro loss |
| --- | --- | --- | --- | --- |
| Pre-raid, 11 December | 1,478 | 180.8 | 13.4 | 2.3% |
| **Pre-raid, new** | 1,427 | 173.1 | 12.7 | 3.2% |
| Pre-raid, new, with Sageblade | 1,493 | 176.2 | 12.7 | 2.8% |
| Pre-raid, new, with Hand of Edward the Odd | 1,486 | 175.4 | 13.1 | 2.4% |
| Raid, 11 December | 1,438 | 145.6 | 6.7 | 5.8% |
| **Raid, new** | 1,459 | 126.7 | 5.6 | 4.6% |
| Raid, new, with Sageblade | 1,563 | 133.3 | 5.7 | 2.8% |
| Raid, new, with Hand of Edward the Odd | 1,558 | 134.0 | 5.8 | 2.0% |

- **Pre-raid.** 4% less damage taken for 3% less threat. New items: Helm of Awareness, Soulforge Handguards, Bone Slicing Hatchet and Libram of Fervor.
- **Raid.** 13% less damage taken, with 1% more threat. New items: Howling Hide, Justice Chestguard, Fallen World Girdle, Talusguard Legplates, Justice Sabatons, Nordrassil's Ward, Basaltus' Seal and Defender's Grip Stabilizer.
- **Weapons.** The search does not use Hand of Edward the Odd (a rare world drop) or Sageblade (an expensive craft). They are upgrades for threat.

## Raid loot for the cloak and the weapon of the raid set

The raid set uses Howling Hide (cloak) and Jang'thraze the Protector (weapon) because of their effects. Howling Hide decreases the attack power of the boss by 60. Jang'thraze absorbs physical damage. The simulation adds the effect of Howling Hide to Demoralizing Roar. A test in the game must confirm this.

| Cloak | Weapon | Threat per sec | Damage taken per sec | TMI |
| --- | --- | --- | --- | --- |
| Howling Hide | Jang'thraze the Protector | 1,458 | 127.3 | 5.6 |
| Cloak of the Verdant Conclave | Jang'thraze the Protector | 1,484 | 131.3 | 5.9 |
| Omenfur Pelt | Jang'thraze the Protector | 1,481 | 131.5 | 5.8 |
| Howling Hide | Amalgamation Splitter | 1,531 | 133.2 | 5.9 |
| Cloak of the Verdant Conclave | Amalgamation Splitter | 1,558 | 136.9 | 6.2 |
| Omenfur Pelt | Amalgamation Splitter | 1,554 | 137.1 | 6.1 |

## Aggro loss

Aggro loss is the chance that one damage dealer takes the boss from the tank during the fight. The check uses one player of each spec: Fury Warrior, Combat Rogue, Hunter, Fire Mage, Demonology Warlock and Retribution.

- A damage dealer takes the boss with more than 110% (melee) or 130% (ranged) of the tank threat.
- The damage dealers start 3 sec after the tank. They do not use abilities that decrease threat.
- The pre-raid tank sets run against the pre-raid damage sets (`../../matched_gear/ec_jobs.json`).
- The raid tank sets run against the raid damage sets of 11 December (`dps_jobs_raid.json`).
- The check makes 10,000 pairs from 2,000 tank fights and 2,000 fights of each spec. The error is about 0.5 points.
- The limit is 5%. The floor of the searches is 1,360 (pre-raid) and 1,450 (raid) threat per sec.

A raid with more than one Warrior or Warlock has more risk. The raid damage sets of 11 December do not have the best items of the corrected pool. Thus, the real raid floor can be higher.

## Item pool corrections

`../../matched_gear/opt.py` has three corrections:

- **Items of patch 1.6 or later (item ids 19000 to 23999).** The old rule removed all of them. Now an item stays if wowsims gives it phase 1, its source is known, and it is not a battleground reward. The pre-raid pool also accepts these items at item level 64 and 65.
- **Raid loot.** The hotfix of 22 December changed the raid loot from item level 64–65 to 68–75. The wowsims data now has its sources. The old rule stopped at item level 65, thus it lost this loot. The new rule uses the source.
- **Names of honor rank gear.** The old rule removed each item with a name such as "Commander" or "Champion". It also removed 18 items that are not PvP gear, for example Phantom Commander Cloak. Now these items stay. None of them improves the two new sets.

Items of phase 2 (not available or not known in wowsims) are out of both pools.

**The other sets still use the old pools.** These are the damage sets, the threat sets, and the Warrior and Druid sets. They need a new search before a comparison with these two sets.

## Files

| File | Content |
| --- | --- |
| search_floor.py | The search. Slot by slot, 3 passes at most, 1,000 iterations for each item (`ITERS=1000`) |
| log_preraid.txt, log_raid.txt | The last search of each set. The start sets come from earlier searches with the old pools |
| zzburst_main.go | The threat of each damage spec, each 0.5 sec |
| aggro.py | The aggro check |
| dps_jobs_raid.json | The raid damage sets of 11 December with the enchants of `enchants_fair.json` |

The tank threat curves come from `../../go/feedback_prot_test.go` with `FEEDBACK_BURST` and `FEEDBACK_BURSTDUMP=<file>`. The tank dump of the search comes from the same test with `FEEDBACK_DUMP`, `FEEDBACK_TALENTS`, `FEEDBACK_ENCHANTS` and `FEEDBACK_CONSUMES=fullsurv`.
