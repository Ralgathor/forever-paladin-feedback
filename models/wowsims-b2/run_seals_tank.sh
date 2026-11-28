#!/bin/bash
# Tank Seal tables of Analysis, Threat (Other Seals, Seals and weapon speed). Usage: ./run_seals_tank.sh <wowsims dir> <prottest binary>. Copy apl/sor.apl.siml and apl/soc.apl.siml to ui/specs/paladin/protection/apls/ first.
export GOTOOLCHAIN=go1.27.3 PATH=$HOME/go/bin:$PATH
W=${1:?wowsims dir}; B=${2:?prottest binary (go test -c in sim/paladin/protection)}; D=$(cd "$(dirname "$0")" && pwd); T=$D/tank_gear
C=$(cd "$W" && git rev-parse --short=9 HEAD)
ids() { python3 -c "import json,sys;d=json.load(open(sys.argv[1]));d=[x.get('id',0) for x in d['items']] if isinstance(d,dict) else d;print(','.join(map(str,(d+[0]*17)[:17])))" "$1"; }
IR=$(ids $T/set_prot.json); ER=$(ids $T/enchants_prot.json)
L1=$D/logs/seals_${C}.log; L2=$D/logs/seals_weapons_${C}.log
LIVE=050050002-05302102213301531-502; SOC=01005-05302102213301531-50223001
echo "# wowsims Forever master ${C}, Protection Paladin, item pool threat set (tank_gear/set_prot.json, enchants_prot.json), full threat consumables (FEEDBACK_CONSUMES=full), 3 min, 3,000 iterations. FEEDBACK_APL: default = Seal of Fury, sor = Seal of Righteousness, soc = Seal of Command (apl/sor.apl.siml, apl/soc.apl.siml; copy to ui/specs/paladin/protection/apls/)." > $L1
run() { # log tag items extra...
  l=$1; tag=$2; I=$3; shift 3
  echo "### $tag | $*" >> $l
  (cd $W/sim/paladin/protection && env FEEDBACK_ITEMS=$I FEEDBACK_ENCHANTS=$ER FEEDBACK_CONSUMES=full "$@" nice $B -test.run TestFeedbackRun -test.v 2>&1 | grep -E '^(TMI|RESULT)') >> $l
}
for P in "" "C25,CP1"; do
  for c in "$LIVE default" "$LIVE sor" "$SOC default" "$SOC sor" "$SOC soc"; do set -- $c
    run $L1 S "$IR" FEEDBACK_DUR=180 PROPOSE=$P FEEDBACK_TALENTS=$1 FEEDBACK_APL=$2; done; done
echo "# Same settings as seals_${C}.log, main hand (slot 14 of FEEDBACK_ITEMS) replaced by WPN, no proposals. WPN: 2243 Hand of Edward the Odd 1.6, 12794 Masterwork Stormhammer 1.6, 871 Flurry Axe 1.5, 13182 Phase Blade 2.1, 18683 Hammer of the Vesper 2.5, 12797 Frostguard 2.8, 6622 Sword of Zeal 2.8, 18048 Mastersmith's Hammer 2.4, 281586 Elderwild Construction Hammer 2.4, 276404 Masterwork Crimson Hammer 2.4, 11684 Ironfoe 2.4." > $L2
for w in 2243 12794 871 13182 18683 12797 6622 18048 281586 276404 11684; do
  I=$(python3 -c "import sys;a=sys.argv[1].split(',');a[14]=sys.argv[2];print(','.join(a))" "$IR" $w)
  for c in "$LIVE default" "$LIVE sor" "$SOC default" "$SOC sor" "$SOC soc"; do set -- $c
    run $L2 "W" "$I" WPN=$w FEEDBACK_DUR=180 PROPOSE= FEEDBACK_TALENTS=$1 FEEDBACK_APL=$2; done; done
echo DONE >> $L2
