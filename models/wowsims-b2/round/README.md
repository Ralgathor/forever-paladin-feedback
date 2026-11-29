# A wowsims round in fewer steps (28 November 2026)

A round is the work after a new wowsims Forever commit: the searches, the checks, the finals and the update of the tables. The round of 28 November (commit dc09e002f0) took about 8 hours. Most of the time went to the gear searches (about 5 hours). The checks ran one job at a time (about 2.5 hours). Two table groups were not in the round: the Retribution Seal plans and the tank Seals. The burst runs had to run again, because the opener APL files were not in the clone.

This folder gives one setup, one driver for all sim jobs, a list of all tables and a delta mode for the searches.

| File | What it does |
| --- | --- |
| setup.sh | Checks out the commit, applies the patches that apply, copies all tests, APL files and tools, builds all binaries once, writes the effect list and the dumps |
| run.py | Runs all sim jobs of the tables in parallel, with a cache. Writes the logs of ../logs |
| tables.json | The source of each table of proposals/ and builds/ (137 tables): a run.py group, a manual step, a model or text |
| check_tables.py | Lists the new tables, the tables with an older commit and the tables of each group |
| delta.py | The items and enchants that the new commit adds or changes |
| searches.sh | The gear searches in order, full or delta |

## Steps of a round

1. **Setup** (about 4 min): `./setup.sh <wowsims clone> <commit>`. The binaries go to `$WORK/bin` (default `~/wowsims-work`). The old paths of the scripts (`/tmp/bin`, `/tmp/prottest`, `/tmp/ms/zzbatch` …) point to them, thus the old scripts also run. The script lists the patches that apply.
2. **Old sets on the new commit:** `python3 run.py <clone> checks_full checks_surv_full` with the sets of the last round. Compare the tank threat and the Retribution DPS with the last logs.
3. **Searches** (only if necessary, see the rule below): `./searches.sh <clone> <commit of the last search> [delta|full]`. Take a new set only with the rules of ../tank_gear/README.md.
4. **All sim jobs:** `python3 run.py <clone>`. It runs 332 jobs of 7 groups, one job for each core (`--jobs N` sets the number; 22.6 min on 4 cores, on commit dc09e002f0). Then it runs the finals and the pure damage average. `--list` shows the groups and their logs.
5. **Tables:** `python3 check_tables.py <commit>` lists the tables of each group. Update each table, then `python3 check_tables.py <commit> --mark <group>`. At the end, the check must give "all tables up to date".
6. **Doc and calculator:** update the doc tabs and the calculator from the repository files, as before.

## Rule for the searches

- **No search** when the new commit adds no pool item (delta.py gives no new item), and the old sets move by less than 0.5% in step 2.
- **Delta search** when the commit adds or changes items, and the old sets move by less than 1% (no change of the sim rules). Only the new or changed items are candidates.
- **Full search** when the old sets move by 1% or more, when the pool rules change, or each fourth round. A change of the rules changes the value of the old items too. Use the screen pass: `SCREEN=250`.

**Test on commit dc09e002f0** (Paladin survival set, from the set of 19 November, the same dump as the round of 28 November):

| Search | Time | Result |
| --- | --- | --- |
| Full, as on 28 November | 16.3 min | 6 slot changes, score 1.0305 (the same as the round of 28 November) |
| Full, `SCREEN=250` | 10.9 min | The same 6 changes and the same set, score 1.0305 |
| Delta (`DELTA`, 559 items from ad6b13af8) | 3.9 min | 1 change (Force of Will), score 1.0021 |

The delta search does not find Helm of Awareness, Talisman of Evasion or Barrier Shield. These items do not change in the commit, but the shield block values do. Thus a commit that changes the rules needs a full search.

**Enchants.** The enchant searches now start from the current enchants. On 28 November, the Paladin searches started with no enchants and needed two passes. With the current enchants, a pass with no change ends the search.

**Enchants in delta mode.** delta.py lists the enchants with a new or changed field of the sim. The UI fields (name, icon, applySpellIds) do not count. In delta mode, the enchant searches test only the slots of these enchants (`ENCH_SLOTS`). With no such enchant, they do not run.

**Test on commit a0c26b1758** (29 November, 30 commits after dc09e002f0, with the sets of 28 November):

| Step | Time | Result |
| --- | --- | --- |
| Setup | 2.4 min | All patches as before, 404 effect items |
| Old sets on the new commit | 6.0 min | Tank threat −0.9% (median), −1.9% at most |
| All sim jobs and finals | 27.5 min | 332 jobs (138 from the cache of the step before) and 5 commands |
| Delta search, 284 items | 84 min | 60 min of it for the enchant searches of all slots. With the rule above: no enchant search, about 24 min |

The enchant searches of all slots found changes of 0.1% to 0.3%, below the rule of 0.5%.

**Full round on commit a0c26b1758.** The delta search gives the Paladin threat set Bracers of Valor and Blackhand's Breadth (+0.53%, more than the rule of 0.5%). The other sets do not change. With the new set, all sim jobs and finals ran in 22.6 min on 4 cores. The pure_average step now writes the summary of `matched_gear/ec_results.json` with `ec_summary.py` (the old command wrote the raw list of solo.py). Then each table of check_tables.py got the values of the new logs, and the check gives "all tables up to date".

## Cache and restart

run.py writes the output of each job to `$WORK/cache/<commit>/`. The key of a job is its binary, test, folder, settings and the spec files of the clone (APL files, gear sets). The jobs run with a clean environment. A failed or empty job does not go to the cache, and its group log goes to `<log>.failed`. After a stop, start the same command again: the jobs with a cache file do not run again. A new build of a binary gives new keys.

## Same values as the old scripts

Each job runs in its own process with the fixed seed of its test, thus the order of the jobs does not change the values. On commit dc09e002f0, the 332 jobs give the same lines as the logs of the round of 28 November, to 9 digits. Only the first line (the header) of each log is new. The jobs with `PROPOSE=C1` panic, as in the earlier logs.
