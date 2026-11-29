#!/bin/bash
# The gear searches of a round, in order (28 November 2026). Run setup.sh first.
# Usage: ./searches.sh <wowsims clone> <commit of the last search> [delta|full] [steps]
#   delta (default): only the new or changed items of the commit are candidates (delta.py). The enchant searches
#         test only the slots of the new or changed enchants (delta_enchants_<commit>.txt), and do not run when
#         there is none. ENCH_SLOTS=<slots> sets the slots by hand.
#   full: all candidates, as in the rounds before 28 November, with the screen pass (SCREEN=250). Run a full search when the old sets move by more than
#         1% on the new commit, when the item pool rules change, or each fourth round.
#   steps (default all): any of tank, sets, tank_ench, shock, dps, dps_ench, separated by commas.
# The logs go to $WORK/search/<commit>/ (log_<tank>[_surv].txt, log_sets_*, log_ench_*, log_<Spec>.txt ...).
# The searches do not change the set files of the repository, except the enchant searches (enchants_*.json,
# enchants_fair.json: check them with git diff). Take a new set only with the rules of tank_gear/README.md
# (0.5% better score at 3,000 iterations).
set -e -o pipefail
W="$(cd "${1:?wowsims clone}" && pwd)"; OLD="${2:?commit of the last search}"; MODE="${3:-delta}"; STEPS="${4:-tank,sets,tank_ench,shock,dps,dps_ench}"
R="$(cd "$(dirname "$0")" && pwd)"; D="$(dirname "$R")"; WORK="${WORK:-$HOME/wowsims-work}"; B="$WORK/bin"
case "$MODE" in delta|full) ;; *) echo "mode must be delta or full, not '$MODE' (usage: $0 <clone> <commit> [delta|full] [steps])"; exit 1;; esac
C9=$(git -C "$W" rev-parse --short=9 HEAD)
[ "$(cat "$WORK/commit")" = "$C9" ] || { echo "the binaries are not for $C9: run setup.sh"; exit 1; }
O="$WORK/search/$C9"; mkdir -p "$O"
has() { case ",$STEPS," in *",$1,"*) return 0;; esac; return 1; }
export EFFECTS="$D/tank_gear/effects_$C9.txt"
unset DELTA
[ "$MODE" = full ] && export SCREEN="${SCREEN:-250}"  # the screen pass: the same sets in about 2/3 of the time (README.md)
if [ "$MODE" = delta ]; then
  python3 "$R/delta.py" "$W" "$OLD" | tee "$O/delta.txt"
  export DELTA="$R/delta_$C9.txt"
  # The slots of the new or changed enchants (the item type of each enchant with the effect id)
  [ -n "$ENCH_SLOTS" ] || ENCH_SLOTS=$(python3 -c "
import json, sys
ids = {int(x) for x in open(sys.argv[2])}
T = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, 12, 12, 13, 13, 14]
ty = {t for e in json.load(open(sys.argv[1]))['enchants'] if e['effectId'] in ids for t in [e.get('type')] + e.get('extraTypes', [])}
print(','.join(str(s) for s in range(17) if T[s] in ty))" "$W/assets/database/db.json" "$R/delta_enchants_$C9.txt")
  echo "enchant slots: ${ENCH_SLOTS:-none (no enchant search)}"
  [ -n "$ENCH_SLOTS" ] && export ENCH_SLOTS || STEPS=$(echo ",$STEPS," | sed 's/,tank_ench,/,/; s/,dps_ench,/,/; s/^,//; s/,$//')
fi
ids() { python3 -c "import json,sys;d=json.load(open(sys.argv[1]));d=[x.get('id',0) for x in d['items']] if isinstance(d,dict) else d;print(','.join(map(str,(d+[0]*17)[:17])))" "$1"; }
# Dumps of the current tank sets (items, enchants, full threat consumables): the start and the reference of the searches
dump() { # tank suffix
  local t=$1 v=$2 b dir test cm=full; [ -n "$v" ] && cm=fullsurv
  case $t in prot) b=prottest; dir=sim/paladin/protection; test=TestFeedbackRun;; war) b=wartest; dir=sim/warrior/protection; test=TestFeedbackRun;;
    bear) b=beartest; dir=sim/druid/feralbear; test=TestFeedbackBear;; esac
  (cd "$W/$dir" && FEEDBACK_DUR=180 FEEDBACK_ITER=10 FEEDBACK_ITEMS=$(ids "$D/tank_gear/set_$t$v.json") FEEDBACK_ENCHANTS=$(ids "$D/tank_gear/enchants_$t$v.json") \
    FEEDBACK_CONSUMES=$cm FEEDBACK_DUMP="$O/cur_$t$v.json" "$B/$b" -test.run $test > /dev/null)
}
T0=$(date +%s); step() { echo "[$(( $(date +%s) - T0 )) s] $*"; }
cd "$D/tank_gear"
for t in prot war bear; do for v in "" _surv; do
  SC=""; [ -n "$v" ] && SC=survival
  if has tank || has sets; then dump $t "$v"; fi
  if has tank; then step "tank search $t$v"
    TANK_SCORE=$SC SUF=$v python3 search_open.py $t "$O/cur_$t$v.json" pool > "$O/log_$t$v.txt"
    { grep -E "^(SLOT|FINAL)" "$O/log_$t$v.txt" || true; } | cut -c1-200; fi
  if has sets; then step "set bonus search $t$v"
    TANK_SCORE=$SC SUF=$v python3 search_sets.py $t "$O/cur_$t$v.json" > "$O/log_sets_$t$v.txt"
    { grep -E "^(BASE5000|C5000)" "$O/log_sets_$t$v.txt" || echo "  no candidate"; } | cut -c1-200; fi
  if has tank_ench; then step "tank enchants $t$v"
    python3 search_enchants.py "$W" $t ${v:+surv} > "$O/log_ench_$t$v.txt"
    { grep -E "^(  ->|FINAL new)" "$O/log_ench_$t$v.txt" || true; } | cut -c1-200; fi
done; done
if has shock; then step "Shockadin search"
  START="$D/tank_gear/set_shock.json" python3 search_tank.py shock "$WORK/dumps/shock.json" > "$O/log_shock.txt"
  { grep -E "^(PROC SLOT|FINAL)" "$O/log_shock.txt" || true; } | cut -c1-200; fi
cd "$D/matched_gear"
if has dps; then for s in DpsWarrior Hunter DemonologyFireBrand Fire Rogue Retribution; do step "damage search $s"
  E=""; [ $s = Hunter ] && E=1
  EPFULL=$E SEED="$D/matched_gear/set_$s.json" python3 main.py $s > /dev/null
  cp /tmp/ms/log_$s.txt /tmp/ms/set_$s.json "$O/"; { grep -E "^(  pass.*->|FINAL)" "$O/log_$s.txt" || true; } | cut -c1-200
done; fi
if has dps_ench; then step "damage enchants"
  python3 enchants_consumables.py
  for s in DpsWarrior Hunter DemonologyFireBrand Fire Rogue Retribution; do
    python3 search_enchants_dps.py "$W" $s > "$O/log_ench_$s.txt"; grep -E "^  ->" "$O/log_ench_$s.txt" || true
  done; fi
step "searches done: $O"
