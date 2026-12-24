#!/bin/bash
# Usage: finals.sh <scratch wowsims-b2> [shock]
S="$1"; W=/tmp/wowsims-forever; B="${WORK:-$HOME/wowsims-work}/bin"; BS2=-05302102313501531-52233000001; F=$S/out/final; mkdir -p $F /tmp/ms/solo
ids() { python3 -c "import json,sys;d=json.load(open(sys.argv[1]));d=[x.get('id',0) for x in d['items']] if isinstance(d,dict) else d;print(','.join(map(str,(d+[0]*17)[:17])))" "$1"; }
cd $S/matched_gear && python3 enchants_consumables.py && python3 solo.py ec_jobs.json $F/ec_out.json && \
python3 -c "
import json;j=json.load(open('ec_jobs.json'));json.dump([x for x in j if x['label']=='both'],open('$F/link_jobs.json','w'))" && \
$B/zzlink $F/link_jobs.json > $F/dps_links.json 2> $F/dps_links.err
J='['
for t in prot war bear; do for v in "" _surv; do cm=full; [ -n "$v" ] && cm=fullsurv
  case $t in prot) b=prottest; dir=sim/paladin/protection; test=TestFeedbackRun; p=paladin/protection;; war) b=wartest; dir=sim/warrior/protection; test=TestFeedbackRun; p=warrior/protection;;
    bear) b=beartest; dir=sim/druid/feralbear; test=TestFeedbackBear; p=druid/feralbear;; esac
  tal=; [ $t = prot ] && tal=$BS2
  (cd "$W/$dir" && FEEDBACK_TALENTS=$tal FEEDBACK_DUR=180 FEEDBACK_ITEMS=$(ids "$S/tank_gear/set_$t$v.json") FEEDBACK_ENCHANTS=$(ids "$S/tank_gear/enchants_$t$v.json") \
    FEEDBACK_CONSUMES=$cm FEEDBACK_DUMP="$F/$t$v.json" "$B/$b" -test.run $test -test.v 2>&1 | grep -E "RESULT|TMI" > $F/$t$v.result)
  J="$J{\"name\":\"$t$v\",\"file\":\"$t$v.json\",\"path\":\"$p\"},"
done; done
if [ -n "$2" ]; then
  (cd $W/sim/paladin/retribution && FEEDBACK_DUR=180 FEEDBACK_BUFFS=full FEEDBACK_SHOCK=1 FEEDBACK_TALENTS=05025210221021--0523330110130033 FEEDBACK_ITEMS=$(ids $S/tank_gear/set_shock.json) \
    FEEDBACK_DUMP=$F/shock.json $B/rettest -test.run TestFeedbackRun -test.v 2>&1 | grep RESULT > $F/shock.result)
  J="$J{\"name\":\"shock\",\"file\":\"shock.json\",\"path\":\"paladin/retribution\"},"
fi
echo "${J%,}]" > $F/jobs.json
$B/zzsets $F $F/jobs.json > $F/tank_links.json 2> $F/tank_links.err
echo done
