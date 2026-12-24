#!/bin/bash
# Usage: [WORK=<work dir of setup.sh>] drive.sh <scratch wowsims-b2 copy> <preraid|raid> [steps: dps,tank,shock]
# TANKS="prot war bear", SKIP="prot_surv" (tank sets to skip), SPECS="Fire Rogue" select the searches.
# Since 24 December 2026 the Protection Paladin searches use the talents of BS2 (../../builds/protection.md).
set -o pipefail
S="$1"; export POOL="$2"; STEPS="${3:-tank,shock,dps}"
W=/tmp/wowsims-forever; WORK="${WORK:-$HOME/wowsims-work}"; B=$WORK/bin; C9=$(cat $WORK/commit); BS2=-05302102313501531-52233000001; O=$S/out; mkdir -p $O
export EFFECTS=$S/tank_gear/effects_$C9.txt SCREEN=250
has() { case ",$STEPS," in *",$1,"*) return 0;; esac; return 1; }
ids() { python3 -c "import json,sys;d=json.load(open(sys.argv[1]));d=[x.get('id',0) for x in d['items']] if isinstance(d,dict) else d;print(','.join(map(str,(d+[0]*17)[:17])))" "$1"; }
T0=$(date +%s); step() { echo "[$(( ($(date +%s) - T0)/60 )) min] $*"; }
dump() { local t=$1 v=$2 out=$3 b dir test cm=full; [ -n "$v" ] && cm=fullsurv
  case $t in prot) b=prottest; dir=sim/paladin/protection; test=TestFeedbackRun;; war) b=wartest; dir=sim/warrior/protection; test=TestFeedbackRun;;
    bear) b=beartest; dir=sim/druid/feralbear; test=TestFeedbackBear;; esac
  local tal=; [ $t = prot ] && tal=$BS2
  (cd "$W/$dir" && FEEDBACK_TALENTS=$tal FEEDBACK_DUR=180 FEEDBACK_ITER=10 FEEDBACK_ITEMS=$(ids "$S/tank_gear/set_$t$v.json") FEEDBACK_ENCHANTS=$(ids "$S/tank_gear/enchants_$t$v.json") \
    FEEDBACK_CONSUMES=$cm FEEDBACK_DUMP="$out" "$B/$b" -test.run $test > /dev/null); }
setline() { grep '^SET ' "$1" | tail -1 | sed 's/^SET //'; }
if has tank; then cd $S/tank_gear
for t in ${TANKS:-prot war bear}; do for v in ${VARS:-"" _surv}; do
  case " $SKIP " in *" $t$v "*) continue;; esac
  SC=""; [ -n "$v" ] && SC=survival
  dump $t "$v" $O/cur_$t$v.json
  step "open search $t$v"
  TANK_SCORE=$SC SUF=$v python3 search_open.py $t $O/cur_$t$v.json pool > $O/log_$t$v.txt 2>&1
  grep -E "^(OUT|SLOT|FINAL)" $O/log_$t$v.txt | cut -c1-220
  setline $O/log_$t$v.txt > set_$t$v.json
  dump $t "$v" $O/cur2_$t$v.json
  step "set bonus search $t$v"
  TANK_SCORE=$SC SUF=$v python3 search_sets.py $t $O/cur2_$t$v.json > $O/log_sets_$t$v.txt 2>&1
  best=$(python3 -c "
import re,sys,json
best=None
for l in open(sys.argv[1]):
    m=re.match(r'^C5000 (.*) (\d+) ([\d.]+) (\{.*?\}) SET (\[.*?\]) \|',l)
    if m and (best is None or float(m.group(3))>best[0]): best=(float(m.group(3)),json.loads(m.group(5)))
if best and best[0]>1.005: print(json.dumps(best[1]))" $O/log_sets_$t$v.txt)
  if [ -n "$best" ]; then echo "  set bonus taken: $best"; echo "$best" > set_$t$v.json
    dump $t "$v" $O/cur3_$t$v.json
    TANK_SCORE=$SC SUF=$v python3 search_open.py $t $O/cur3_$t$v.json pool > $O/log2_$t$v.txt 2>&1
    grep -E "^(OUT|SLOT|FINAL)" $O/log2_$t$v.txt | cut -c1-220; setline $O/log2_$t$v.txt > set_$t$v.json; fi
done; done; fi
if has shock; then cd $S/tank_gear; step "Shockadin open search"
  python3 search_open.py shock $WORK/dumps/shock.json pool > $O/log_shock.txt 2>&1
  grep -E "^(OUT|SLOT|FINAL)" $O/log_shock.txt | cut -c1-220; setline $O/log_shock.txt > set_shock.json; fi
if has dps; then cd $S/matched_gear
for s in ${SPECS:-Retribution DpsWarrior Hunter DemonologyFireBrand Fire Rogue}; do step "damage search $s"
  E=""; [ $s = Hunter ] && E=1
  EPFULL=$E SEED=$S/matched_gear/set_$s.json python3 main.py $s > $O/stdout_$s.txt 2>&1
  cp /tmp/ms/log_$s.txt $O/; cp /tmp/ms/set_$s.json set_$s.json
  grep -E "^(  pass.*->|FINAL|SET)" $O/log_$s.txt | cut -c1-300
done; fi
step "done"
