# Run with a wowsims Forever checkout at commit acf2abe6d0, with zz_weights_test.go in cmd/wowsimcli/cmd.
cd "${WOWSIMS:-$HOME/work/forever}/cmd/wowsimcli/cmd"
# The Balanced BiS Protection set (prot_bis.json) ran the same prot step on wowsims master 9d41fb0 (8 December 2026), with its default Protection build.
export ZW_HOLY_APL='{"type":"TypeAPL","prepullActions":[{"action":{"castSpell":{"spellId":{"spellId":1328548},"target":{"type":"Self"}}},"doAtValue":{"const":{"val":"-2s"}}}],"priorityList":[{"action":{"castSpell":{"spellId":{"spellId":20216},"target":{"type":"Self"}},"condition":{"not":{"val":{"spellIsCasting":{"spellId":{"spellId":25292}}}}}}},{"action":{"castSpell":{"spellId":{"spellId":25292},"target":{"type":"Self"}}}}]}'
DPS='[{"key":"strength","stats":{"0":40}},{"key":"agility","stats":{"1":40}},{"key":"intellect","stats":{"3":40}},{"key":"spirit","stats":{"13":40}},{"key":"spellDamage","stats":{"5":40}},{"key":"holyDamage","stats":{"9":40}},{"key":"attackPower","stats":{"14":80}},{"key":"hit","stats":{"17":20},"side":"down"},{"key":"hit_above","stats":{"17":20},"side":"up"},{"key":"crit","stats":{"18":28}},{"key":"haste","stats":{"19":20}},{"key":"expertise","stats":{"21":20},"side":"down"},{"key":"expertise_above","stats":{"21":20},"side":"up"},{"key":"mp5","stats":{"31":10}},{"key":"dps","pseudo":{"0":5}}'
TANK=',{"key":"stamina","stats":{"2":40}},{"key":"defense","stats":{"22":20}},{"key":"dodge","stats":{"25":24}},{"key":"parry","stats":{"26":30}},{"key":"block","stats":{"23":10}},{"key":"blockValue","stats":{"24":20}},{"key":"armor","stats":{"27":300}}'
HEAL='[{"key":"healing","stats":{"4":40}},{"key":"spellDamage","stats":{"4":40,"5":40}},{"key":"intellect","stats":{"3":40}},{"key":"spirit","stats":{"13":40}},{"key":"mp5","stats":{"31":10}},{"key":"crit","stats":{"18":28}},{"key":"haste","stats":{"19":20}},{"key":"stamina","stats":{"2":40}}]'
export ZW_ITERS=${ZW_ITERS:-20000}
ZW_SPEC=ret ZW_OUT=${ZW_DIR:-.}/ret.json ZW_STEPS="$DPS]" go test -tags with_db -count=1 -timeout 2h -run TestZZWeights . > /dev/null
ZW_SPEC=shock ZW_OUT=${ZW_DIR:-.}/shock.json ZW_STEPS="$DPS]" go test -tags with_db -count=1 -timeout 2h -run TestZZWeights . > /dev/null
ZW_SPEC=prot ZW_OUT=${ZW_DIR:-.}/prot.json ZW_STEPS="$DPS$TANK]" go test -tags with_db -count=1 -timeout 2h -run TestZZWeights . > /dev/null
ZW_SPEC=holy ZW_OUT=${ZW_DIR:-.}/holy.json ZW_STEPS="$HEAL" go test -tags with_db -count=1 -timeout 2h -run TestZZWeights . > /dev/null
echo done
