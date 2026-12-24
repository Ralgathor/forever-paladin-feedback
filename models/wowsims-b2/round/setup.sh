#!/bin/bash
# One setup for a wowsims round (28 November 2026). It replaces the copy and build steps of ../run.sh,
# ../tank_gear/run_pool.sh, ../run_seals_tank.sh and the search READMEs.
# Usage: [WORK=<work dir>] ./setup.sh <wowsims clone> <commit>   (run.py and searches.sh read the same WORK variable)
#   - Checks out <commit> (the clone must have no local work: the script resets it).
#   - Applies each patch of PATCHES only if all its hunks apply (patch --dry-run), and lists the result.
#   - Generates the protobuf code, copies the feedback tests, the APL files and the cmd tools.
#   - Builds all test binaries and tools once into $WORK/bin (default: $HOME/wowsims-work).
#   - Makes the old paths of the scripts (/tmp/bin, /tmp/prottest, /tmp/zztank, /tmp/ms/zzbatch, /tmp/wowsims-forever)
#     point to these files. Thus, the old scripts run with no change.
#   - Writes the effect list (../tank_gear/effects_<commit>.txt), the spec test dumps (/tmp/zzdump) and the tank dumps
#     ($WORK/dumps). The searches need them.
# Needs Go (the toolchain of go.mod is downloaded if necessary), Python 3 with grpcio-tools, protoc-gen-go v1.36.10.
set -e
W="$(cd "${1:?wowsims clone}" && pwd)"; C="${2:?commit}"; WORK="${WORK:-$HOME/wowsims-work}"
[ -z "$3" ] || { echo "the work dir is the WORK variable: WORK=$3 $0 $1 $2"; exit 1; }
D="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$WORK/bin" "$WORK/dumps" "$WORK/ms"
export PATH="$HOME/go/bin:$PATH"
cd "$W"
git reset -q --hard; git clean -fdq sim ui cmd 2>/dev/null || true
git checkout -q "$C"
C9=$(git rev-parse --short=9 HEAD)
echo "wowsims $C9 ($(git log -1 --format=%cs))"

# Patches. talents.patch and notes-2-november.patch are for commits before 9a8624af9, judgement-ranged.patch
# for commits before 6084403a9. threat-options.patch does not apply since 8c7b5a5f5 (its options are then not active).
PATCHES="${PATCHES:-patches/talents-9a8624af9.patch patches/burst-threat.patch patches/threat-options.patch patches/cr3.patch matched_gear/dump.patch}"
for p in $PATCHES; do
  if patch -p1 --fuzz=3 --dry-run -s < "$D/$p" > /dev/null 2>&1; then
    patch -p1 --fuzz=3 -s < "$D/$p"; echo "patch $p: applied"
  else echo "patch $p: NOT applied"; fi
done

GRPC_PROTO="$(python3 -c 'import grpc_tools, os; print(os.path.join(os.path.dirname(grpc_tools.__file__), "_proto"))')"
python3 -m grpc_tools.protoc -I=./proto -I="$GRPC_PROTO" \
  --go_opt=Mgoogle/protobuf/descriptor.proto=google.golang.org/protobuf/types/descriptorpb --go_out=./sim/core ./proto/*.proto

# Feedback tests and flags
cp "$D/go/proposals_sim.go" sim/paladin/
cp "$D/go/feedback_run_test.go" "$D/go/feedback_levelup_test.go" sim/paladin/retribution/
cp "$D/go/feedback_prot_test.go" sim/paladin/protection/feedback_run_test.go
[ -d sim/paladin/holy ] && cp "$D/go/feedback_holy_test.go" sim/paladin/holy/   # the Holy sim is new in December 2026
cp "$D/go/feedback_warrior_test.go" sim/warrior/protection/feedback_run_test.go
cp "$D/go/feedback_bear_test.go" sim/druid/feralbear/
cp "$D/go/feedback_warrior_dps_test.go" sim/warrior/dps/feedback_dps_test.go
# APL files of the burst and Seal runs (the round of 28 November missed them once)
cp "$D/apl/furyopen.apl.json" "$D/apl/furyopen1.apl.json" "$D/apl/sor.apl.siml" "$D/apl/soc.apl.siml" ui/specs/paladin/protection/apls/
cp "$D/apl/charge.apl.json" ui/specs/warrior/protection/apls/
cp "$D/apl/fb_aoe.apl.siml" ui/specs/paladin/retribution/apls/   # groups of enemies (../build_search)
# Retribution Seal plan APLs (seal_plans_apl.py writes them into the clone)
python3 "$D/seal_plans_apl.py" "$W" > /dev/null
# cmd tools
for t in matched_gear/zzbatch matched_gear/zzlink tank_gear/zztank tank_gear/zzeffects sets/zzsets; do
  n=$(basename $t); mkdir -p cmd/$n; cp "$D/${t}_main.go" cmd/$n/main.go
done

# Build (go test -c and go build use all cores; one at a time keeps the memory low)
B="$WORK/bin"
build_test() { (cd "$1" && go test -tags with_db -c -o "$B/$2" .) && echo "built $2"; }
# Since a42b7bb5e (23 December 2026) the wowsims Retribution test has other names, and rettest does not build.
# Then there is no Shockadin dump, and the shock step does not run. The other searches do not need it.
rm -f "$B/rettest"
build_test sim/paladin/retribution rettest || {
  echo "rettest: NOT built (no Shockadin dump)"
  rm -f sim/paladin/retribution/feedback_*_test.go   # they stop the build of the wowsims test, thus the Retribution spec dump
}
build_test sim/paladin/protection prottest
[ -d sim/paladin/holy ] && build_test sim/paladin/holy holytest
build_test sim/warrior/protection wartest
build_test sim/druid/feralbear beartest
build_test sim/warrior/dps wardps
for n in zzbatch zzlink zztank zzeffects zzsets; do go build -tags with_db -o "$B/$n" ./cmd/$n || exit 1; echo "built $n"; done
rm -f "$WORK/commit"   # the ready mark of run.py and searches.sh: written at the end, after all steps

# Old paths of the scripts
# A real file or folder at an old path holds old binaries or an old database: stop, so that no script uses them.
lnk() { if [ -e "$2" ] && [ ! -L "$2" ]; then echo "ERROR: $2 is not a link. Move it away, then run setup.sh again."; exit 1; else ln -sfn "$1" "$2"; fi; }
lnk "$B" /tmp/bin
for x in rettest prottest wartest beartest wardps zztank; do lnk "$B/$x" /tmp/$x; done
mkdir -p "$WORK/ms"; lnk "$WORK/ms" /tmp/ms; ln -sfn "$B/zzbatch" "$WORK/ms/zzbatch"
[ "$W" = /tmp/wowsims-forever ] || lnk "$W" /tmp/wowsims-forever

# Effect list of the searches
"$B/zzeffects" > "$D/tank_gear/effects_$C9.txt.tmp"; mv "$D/tank_gear/effects_$C9.txt.tmp" "$D/tank_gear/effects_$C9.txt"; echo "effects: $(wc -l < "$D/tank_gear/effects_$C9.txt") items"

# Dumps. Spec tests: /tmp/zzdump/Test<Spec>-Average-Default.json (matched_gear). The golden values of the
# wowsims tests can fail: only the dumps count.
rm -rf /tmp/zzdump; mkdir -p /tmp/zzdump   # no dump of an earlier commit stays
(ZZDUMP=/tmp/zzdump go test -tags with_db ./sim/... -run '^Test(Retribution|DpsWarrior|Hunter|Rogue|Fire|Demonology[A-Za-z]*)$' -count=1 > /dev/null 2>&1 || true)
for s in Retribution DpsWarrior Hunter Rogue Fire DemonologyFireBrand; do
  [ -s /tmp/zzdump/Test$s-Average-Default.json ] || { echo "ERROR: no spec dump for $s (its wowsims test does not run on this commit)"; exit 1; }
done
echo "spec dumps: $(ls /tmp/zzdump | grep -c Average-Default)"
# Tank dumps: the default sets (no FEEDBACK_ITEMS), as the searches of ../tank_gear need them.
(cd sim/paladin/protection && FEEDBACK_DUR=180 FEEDBACK_ITER=10 FEEDBACK_DUMP="$WORK/dumps/prot.json" "$B/prottest" -test.run TestFeedbackRun > /dev/null)
(cd sim/warrior/protection && FEEDBACK_DUR=180 FEEDBACK_ITER=10 FEEDBACK_DUMP="$WORK/dumps/war.json" "$B/wartest" -test.run TestFeedbackRun > /dev/null)
(cd sim/druid/feralbear && FEEDBACK_DUR=180 FEEDBACK_ITER=10 FEEDBACK_DUMP="$WORK/dumps/bear.json" "$B/beartest" -test.run TestFeedbackBear > /dev/null)
[ -x "$B/rettest" ] && (cd sim/paladin/retribution && FEEDBACK_DUR=180 FEEDBACK_ITER=10 FEEDBACK_BUFFS=full FEEDBACK_SHOCK=1 FEEDBACK_DUMP="$WORK/dumps/shock.json" "$B/rettest" -test.run TestFeedbackRun > /dev/null)
SH=shock; [ -x "$B/rettest" ] || SH=
for x in prot war bear $SH; do [ -s "$WORK/dumps/$x.json" ] || { echo "ERROR: no tank dump $x.json"; exit 1; }; done
ls "$WORK/dumps"
echo "$C9" > "$WORK/commit"
echo "setup done: wowsims $C9, binaries in $B"
