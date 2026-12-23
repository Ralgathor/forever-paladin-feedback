"""Holy APL variants for the talent search (wowsims Forever APLRotation JSON)."""
import json, copy, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE); os.makedirs("apl", exist_ok=True)   # not in git: this script writes the files again
W = os.environ.get("WOWSIMS", "/tmp/wowsims-forever")
base = json.load(open(W + '/ui/specs/paladin/holy/builds/holy_testing.build.json'))['player']['rotation']
P1 = {"type": "Player", "index": 1}
RND = {"type": "RandomFriendlyTarget"}
def sp(i, r=None):
    d = {"spellId": i}
    if r: d["rank"] = r
    return {"spellId": d}
def cast(i, r=None, tgt=None):
    c = {"castSpell": sp(i, r)}
    if tgt: c["castSpell"]["target"] = tgt
    return c
def ready(i, r=None): return {"spellIsReady": sp(i, r)}
manaGT = lambda v: {"cmp": {"op": "OpGt", "lhs": {"currentManaPercent": {}}, "rhs": {"const": {"val": v}}}}
pace = {"cmp": {"op": "OpGt", "lhs": {"currentManaPercent": {}}, "rhs": {"remainingTimePercent": {}}}}
def AND(*v): return {"and": {"vals": list(v)}}
consumes = base["priorityList"][:3]   # Major Mana Potion, Demonic/Dark Rune, conjured gem at 50% mana
HS, LV, DF, HL, FOL = 25903, 1311595, 20216, 25292, 19943
def rot(items):
    r = {"type": "TypeAPL", "prepullActions": base["prepullActions"], "priorityList": consumes + [{"action": a} for a in items]}
    return r
def lvhs(cond):
    a = {"strictSequence": {"actions": [cast(LV, 3, P1), cast(HS, 4, P1)]}}
    a["condition"] = AND(ready(HS, 4), cond) if cond else ready(HS, 4)
    return a
def dfseq(spell, r, tgt):
    return {"condition": ready(DF), "strictSequence": {"actions": [cast(DF), cast(spell, r, tgt)]}}
def c(cond, a):
    a = dict(a); a["condition"] = cond; return a
V = {}
# hps: the most healing each sec, mana not counted (Holy Light rank 9 spam, Holy Shock and Light's Vigil on cooldown)
V["hps"] = rot([lvhs(None), cast(HS, 4, RND), dfseq(HL, 9, RND), cast(HL, 9, RND)])
# pace: spend the mana evenly over the fight. Holy Light and Holy Shock only while the mana % is above the time left %
V["pace"] = rot([lvhs(pace), c(pace, cast(HS, 4, RND)), dfseq(HL, 9, RND), c(pace, cast(HL, 9, RND)), cast(FOL, 6, RND)])
# eff: the most healing for each mana point (Flash of Light only, Divine Favor on Holy Light)
V["eff"] = rot([dfseq(HL, 9, RND), cast(FOL, 6, RND)])
# the wowsims preset (Holy Light rank 8 above 80% mana, Light's Vigil and Holy Shock above 50%)
V["preset"] = base
for k, v in V.items():
    json.dump(v, open(f"apl/{k}.json", "w"))
print(list(V))
# Variants without Light's Vigil, and Flash of Light with Holy Shock on the Oath target
V2 = {}
V2["hps_nolv"] = rot([cast(HS, 4, P1), dfseq(HL, 9, RND), cast(HL, 9, RND)])
V2["pace_nolv"] = rot([c(pace, cast(HS, 4, P1)), dfseq(HL, 9, RND), c(pace, cast(HL, 9, RND)), cast(FOL, 6, RND)])
V2["eff_hs"] = rot([cast(HS, 4, P1), dfseq(HL, 9, RND), cast(FOL, 6, RND)])
for k, v in V2.items():
    json.dump(v, open(f"apl/{k}.json", "w"))
print(list(V2))
# Rotations of the healing model for raids: Light's Vigil and Holy Shock only, wait for mana between them
RND_LV = lambda: {"condition": ready(HS, 4), "strictSequence": {"actions": [cast(LV, 3, P1), cast(HS, 4, P1)]}}
V4 = {"lv_wait": rot([RND_LV(), cast(HS, 4, P1)]),
      "lv_first": rot([RND_LV()]),
      "lv_fol": rot([RND_LV(), cast(HS, 4, P1), c(pace, cast(FOL, 6, RND))]),
      "lv_hl": rot([RND_LV(), cast(HS, 4, P1), c(pace, cast(HL, 9, RND))]),
      "hs_wait": rot([cast(HS, 4, P1)])}
for k, v in V4.items():
    json.dump(v, open(f"apl/{k}.json", "w"))
# Builds without Divine Favor or Holy Shock: wowsims keeps an action whose condition names a spell the build lacks and
# drops only the condition. Thus each rotation has variants without the actions of these spells.
def strip(r, ids):
    def uses(x): return any(f'"spellId": {i}' in json.dumps(x) for i in ids)
    r = copy.deepcopy(r)
    r["priorityList"] = [a for a in r["priorityList"] if not uses(a)]
    r["prepullActions"] = [a for a in r.get("prepullActions", []) if not uses(a)]
    return r
ALL = dict(V, **V2, **V4)
for k, v in ALL.items():
    json.dump(strip(v, [DF]), open(f"apl/{k}_nodf.json", "w"))
    json.dump(strip(v, [HS, LV]), open(f"apl/{k}_nohs.json", "w"))
    json.dump(strip(v, [DF, HS, LV]), open(f"apl/{k}_nodf_nohs.json", "w"))
    json.dump(strip(v, [LV]), open(f"apl/{k}_nolvx.json", "w"))
    json.dump(strip(v, [DF, LV]), open(f"apl/{k}_nodf_nolvx.json", "w"))
OATH = 1328548
for k, v in ALL.items():   # no Oath of Light: no prepull Oath
    for suf in ["", "_nodf", "_nohs", "_nodf_nohs", "_nolvx", "_nodf_nolvx"]:
        r = json.load(open(f"apl/{k}{suf}.json"))
        json.dump(strip(r, [OATH]), open(f"apl/{k}{suf}_nooath.json", "w"))
# No Light's Vigil, Holy Shock on a random target (the case where Boundless Light can work)
V3 = {"hps_nolv_rnd": rot([cast(HS, 4, RND), dfseq(HL, 9, RND), cast(HL, 9, RND)])}
V3["pace_nolv_rnd"] = rot([c(pace, cast(HS, 4, RND)), dfseq(HL, 9, RND), c(pace, cast(HL, 9, RND)), cast(FOL, 6, RND)])
for k, v in V3.items():
    json.dump(v, open(f"apl/{k}.json", "w"))
