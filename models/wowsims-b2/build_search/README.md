# Talent build search (23 December 2026)

These scripts find and test the talent builds of `builds/`. The values use wowsims Forever master fd919354c of 21 December 2026.

**Setup.** Run `../round/setup.sh <clone> fd919354c`. It builds the test binaries, with the Holy test. The scripts read the paths `WOWSIMS` (default: /tmp/wowsims-forever) and `WOWSIMS_BIN` (default: /tmp/bin). Then run `python3 mkapl.py` one time: it writes the Holy rotations to `apl/` (not in git).

| File | What it does |
| --- | --- |
| bsearch.py | A hill climb for one spec, one goal and one tree: `python3 bsearch.py prot threat beta <code>` |
| builds.json, evaluate.py | The final values of the builds: `python3 evaluate.py holy`, `prot` or `ret`. Holy uses the best of 10 rotations for each case |
| ablate.py | Removes each talent from a build and measures the change, with 4 random seeds |
| cand.py, long.json, long_ret.json | Compares selected builds with 4 random seeds, also in 8 min fights: `IT=700 python3 cand.py prot long.json 480 boss`, `IT=1500 python3 cand.py ret long_ret.json 180,480 st` (or `180 fresh`, `180,480 lean`: five raid buffs). The log name has the lengths and the case |
| holy_values.py | The value of each healing talent (about 8 min on 4 cores) |
| holy_check.py | `python3 holy_check.py > logs/holy_check.out`: HB1 and HB2 against HB3 and HB4, and Boundless Light with Holy Shock on random targets |
| mkapl.py | Writes the Holy rotations, and a variant of each for builds without a spell |
| gentrees.js | Writes `../trees.json` from the calculator: `node gentrees.js ../../../calculator/index.html ../trees.json` |
| logs/ | The climbs, and the results as JSON |

**Lessons**

- A climb scores one goal. A point with no effect on this goal goes to a random talent. Thus, run ablate.py on each new build.
- A climb moves 1 or 2 points. It cannot find Improved Seals (10 points). Test such builds by hand.
- wowsims keeps an action when its condition names a spell that the build does not have. It removes only the condition. Thus, each build without a spell needs its own rotation file.
- Use random seeds that are far apart. The iterations of two near seeds overlap.
