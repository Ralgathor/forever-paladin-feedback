package protection

import (
	"encoding/json"
	"fmt"
	"os"
	"strconv"
	"strings"
	"testing"

	"github.com/wowsims/forever/sim/core"
	"github.com/wowsims/forever/sim/core/proto"
	"github.com/wowsims/forever/sim/core/stats"
	"google.golang.org/protobuf/encoding/protojson"
	googleproto "google.golang.org/protobuf/proto"
)

// FEEDBACK_DUR (sec), PROPOSE flags. Prints DTPS, TPS and the boss attack table on the tank.
func TestFeedbackRun(t *testing.T) {
	if os.Getenv("FEEDBACK_DUR") == "" {
		t.Skip()
	}
	dur, _ := strconv.ParseFloat(os.Getenv("FEEDBACK_DUR"), 64)
	talents := DefaultProtectionTalents
	if v := os.Getenv("FEEDBACK_TALENTS"); v != "" {
		talents = v
	}
	player := &proto.Player{
		Name: "Prot", Race: proto.Race_RaceHuman, Class: proto.Class_ClassPaladin,
		Equipment:     feedbackItems(core.GetGearSet("../../../ui/specs/paladin/protection/gear_sets", "default").GearSet),
		Consumables:   feedbackConsumes(),
		TalentsString: talents,
		Spec:          DefaultOptions,
		Rotation:      core.GetAplRotation("../../../ui/specs/paladin/protection/apls", feedbackApl()).Rotation,
		BonusStats:    feedbackBonus(),
		Buffs:         core.FullTankIndividualBuffs,
		Profession1:   proto.Profession_Engineering, Profession2: proto.Profession_Enchanting,
		DistanceFromTarget: 5,
		HealingModel:       &proto.HealingModel{BurstWindow: 6},
		InFrontOfTarget:    true,
	}
	enc := core.MakeSingleTargetEncounter(5)
	enc.Duration = dur
	// FEEDBACK_BOSS: "fast" = a swing each 1.2 sec with 60% damage (same damage each sec), "dw" = a boss with two weapons.
	if v := os.Getenv("FEEDBACK_BOSS"); v != "" {
		for _, tg := range enc.Targets {
			if strings.Contains(v, "fast") {
				tg.SwingSpeed, tg.MinBaseDamage = 1.2, tg.MinBaseDamage*0.6
			}
			if strings.Contains(v, "dw") {
				tg.DualWield = true
			}
		}
	}
	ntg := 1
	if v := os.Getenv("FEEDBACK_TARGETS"); v != "" {
		ntg, _ = strconv.Atoi(v)
		t0 := core.FreshDefaultTargetConfig()
		t0.MinBaseDamage *= 1.0 / 3
		enc.Targets = nil
		for i := 0; i < ntg; i++ {
			enc.Targets = append(enc.Targets, t0)
		}
	}
	raid := core.SinglePlayerRaidProto(player, core.FullPartyBuffs, core.FullRaidBuffs, core.FullDebuffs)
	raid.Tanks = append(raid.Tanks, &proto.UnitReference{Type: proto.UnitReference_Player, Index: 0})
	feedbackPrintStats(raid)
	rsr := &proto.RaidSimRequest{Raid: raid, Encounter: enc, SimOptions: &proto.SimOptions{Iterations: feedbackIter(), RandomSeed: feedbackSeed()}}
	if os.Getenv("FEEDBACK_BURST") != "" {
		enc.DurationVariation = 0 // the burst windows need the same fight length
		core.BurstStart()
	}
	if os.Getenv("FEEDBACK_LOG") != "" {
		rsr.SimOptions.Debug = true
		rsr.SimOptions.Iterations = 1
	}
	if d := os.Getenv("FEEDBACK_DUMP"); d != "" { // the request as JSON, for the wowsims links of sets/ (models/wowsims-b2/sets)
		b, _ := protojson.Marshal(rsr)
		os.WriteFile(d, b, 0644)
	}
	res := core.RunRaidSim(rsr)
	if os.Getenv("FEEDBACK_LOG") != "" {
		fmt.Println(res.Logs)
	}
	if os.Getenv("FEEDBACK_SRC") != "" {
		for _, a := range res.RaidMetrics.Parties[0].Players[0].Actions {
			thr, casts, dmg := 0.0, 0.0, 0.0
			for _, tm := range a.Targets {
				thr += tm.Threat
				casts += float64(tm.Casts)
				dmg += tm.Damage
			}
			if thr != 0 {
				fmt.Printf("SRC %v threat=%.1f casts=%.2f damage=%.1f\n", a.Id, thr/float64(rsr.SimOptions.Iterations), casts/float64(rsr.SimOptions.Iterations), dmg/float64(rsr.SimOptions.Iterations))
			}
		}
	}
	if os.Getenv("FEEDBACK_BURST") != "" {
		core.BurstReport(os.Getenv("FEEDBACK_BURST"), int(rsr.SimOptions.Iterations), []float64{1.5, 3, 4.5, 6, 8, 10, 15, 20, 30}, []float64{3, 6, 10})
		if f := os.Getenv("FEEDBACK_BURSTDUMP"); f != "" { // the threat timelines (bis/threat_floor/aggro.py)
			b, _ := json.Marshal(core.BurstTimelines())
			os.WriteFile(f, b, 0644)
		}
	}
	if res.Error != nil {
		t.Fatal(res.Error.Message)
	}
	u := res.RaidMetrics.Parties[0].Players[0]
	per := make([]float64, ntg)
	for _, a := range u.Actions {
		for _, tm := range a.Targets {
			if int(tm.UnitIndex) < ntg {
				per[tm.UnitIndex] += tm.Threat / float64(feedbackIter()) / dur
			}
		}
	}
	fmt.Printf("PERTARGET %v\n", per)
	if os.Getenv("FEEDBACK_MANA") != "" {
		for _, r := range u.Resources {
			if r.Type == proto.ResourceType_ResourceTypeMana {
				fmt.Printf("MANA %v events=%.1f gain=%.2f\n", r.Id, float64(r.Events)/3000, r.ActualGain/dur)
			}
		}
	}
	var casts, hits, crits, miss, dodge, parry, block, crush float64
	for _, a := range res.EncounterMetrics.Targets[0].Actions {
		for _, tm := range a.Targets {
			if os.Getenv("FEEDBACK_RAW") != "" {
				fmt.Printf("RAW %v casts=%d hits=%d crits=%d miss=%d dodge=%d parry=%d block=%d crush=%d glance=%d\n", a.Id, tm.Casts, tm.Hits, tm.Crits, tm.Misses, tm.Dodges, tm.Parries, tm.Blocks, tm.Crushes, tm.Glances)
			}
			hits += float64(tm.Hits)
			crits += float64(tm.Crits)
			miss += float64(tm.Misses)
			dodge += float64(tm.Dodges)
			parry += float64(tm.Parries)
			block += float64(tm.Blocks)
			crush += float64(tm.Crushes)
			casts += float64(tm.Casts)
		}
	}
	var extra float64
	for _, a := range u.Actions {
		if os.Getenv("FEEDBACK_RAW") != "" && a.Id.GetOtherId() == proto.OtherAction_OtherActionAttack {
			fmt.Printf("PACT %v %d\n", a.Id, a.Targets[0].Casts)
		}
		if a.Id.GetOtherId() == proto.OtherAction_OtherActionAttack && a.Id.Tag == 1326084 {
			for _, tm := range a.Targets {
				extra += float64(tm.Casts)
			}
		}
	}
	if u.Tmi != nil {
		fmt.Printf("TMI avg=%.2f std=%.2f\n", u.Tmi.Avg, u.Tmi.Stdev)
	}
	fmt.Printf("EXTRA per min=%.2f\n", extra/3000/(dur/60))
	all := casts
	_ = hits
	fmt.Printf("RESULT dur=%.0f propose=%q tps=%.1f dps=%.1f dtps=%.1f swings=%.1f hit=%.1f%% miss=%.1f%% dodge=%.1f%% parry=%.1f%% block=%.1f%% crit=%.1f%% crush=%.1f%%\n",
		dur, os.Getenv("PROPOSE"), u.Threat.Avg, u.Dps.Avg, u.Dtps.Avg, all/3000, 100*hits/all, 100*miss/all, 100*dodge/all, 100*parry/all,
		100*block/all, 100*crits/all, 100*crush/all)
}

// FEEDBACK_ITER: iterations (default 3000). FEEDBACK_BONUS: bonus stats "index:value,..." (proto Stat order).
func feedbackIter() int32 {
	if v := os.Getenv("FEEDBACK_ITER"); v != "" {
		n, _ := strconv.Atoi(v)
		return int32(n)
	}
	return 3000
}

func feedbackBonus() *proto.UnitStats {
	v := os.Getenv("FEEDBACK_BONUS")
	if v == "" {
		return nil
	}
	st := make([]float64, stats.SimStatsLen)
	for _, kv := range strings.Split(v, ",") {
		p := strings.SplitN(kv, ":", 2)
		i, _ := strconv.Atoi(p[0])
		x, _ := strconv.ParseFloat(p[1], 64)
		st[i] += x
	}
	return &proto.UnitStats{Stats: st}
}

func feedbackApl() string {
	if v := os.Getenv("FEEDBACK_APL"); v != "" {
		return v
	}
	return "default"
}

// feedbackItems: FEEDBACK_ITEMS is a comma list of 17 item ids (0 = empty slot), for example the pool sets of
// tank_gear/. The enchants of the default set stay on their slots.
func feedbackItems(eq *proto.EquipmentSpec) *proto.EquipmentSpec {
	return feedbackEnchants(feedbackItemIds(eq))
}

// feedbackEnchants: FEEDBACK_ENCHANTS is a comma list of 17 enchant ids, one for each slot (0 = no enchant, "-" = keep
// the enchant of the set). It replaces the enchants of the set (18 November 2026: the same enchant rules for all specs,
// ../tank_gear/enchants_<tank>[_surv].json, ../matched_gear/enchants_fair.json). An empty slot takes no enchant.
func feedbackEnchants(eq *proto.EquipmentSpec) *proto.EquipmentSpec {
	v := os.Getenv("FEEDBACK_ENCHANTS")
	if v == "" {
		return eq
	}
	for i, s := range strings.Split(v, ",") {
		s = strings.TrimSpace(s)
		if i >= len(eq.Items) || eq.Items[i] == nil || s == "-" {
			continue
		}
		e, _ := strconv.Atoi(s)
		if eq.Items[i].Id == 0 {
			e = 0
		}
		eq.Items[i].Enchant = int32(e)
	}
	return eq
}

func feedbackItemIds(eq *proto.EquipmentSpec) *proto.EquipmentSpec {
	v := os.Getenv("FEEDBACK_ITEMS")
	if v == "" {
		return eq
	}
	out := &proto.EquipmentSpec{}
	for i, s := range strings.Split(v, ",") {
		id, _ := strconv.Atoi(strings.TrimSpace(s))
		it := &proto.ItemSpec{Id: int32(id)}
		if i < len(eq.Items) && eq.Items[i] != nil && id != 0 {
			it.Enchant = eq.Items[i].Enchant
			if eq.Items[i].Id == it.Id { // the same item: keep its random suffix
				it.RandomSuffix = eq.Items[i].RandomSuffix
			}
		}
		out.Items = append(out.Items, it)
	}
	return out
}

// feedbackConsumables: wowsims has no Protection Paladin consumable preset (DefaultConsumables is only a
// Demonic Rune). The tank comparison gives the Paladin the same number of tank consumables as the Protection
// Warrior test (ui/specs/warrior/protection/presets.ts), with Paladin choices: Greater Arcane Elixir in place of
// Winterfall Firewater, and Wizard Oil (Brilliant Wizard Oil until 14 December 2026) in place of the Dense Sharpening Stone. Checked on the survival
// set with C-P1 (3,000 iterations): these give the most threat of the mixes tested.
// FEEDBACK_CONSUMES=default keeps the Demonic Rune only (the runs before 4 November evening).
func feedbackConsumables() *proto.ConsumesSpec {
	if os.Getenv("FEEDBACK_CONSUMES") == "default" {
		return DefaultConsumables
	}
	return &proto.ConsumesSpec{
		OffensivePotId: 250943, // Major Frenzy Potion
		FoodId:         20452,  // Smoked Desert Dumplings
		ExplosiveId:    260817, // EZ-Thro Dark Bomb
		MhImbueId:      20750,  // Wizard Oil (Brilliant Wizard Oil left the sim on 11 December 2026: Zul'Gurub is not in phase 1)
		ConjuredId:     9421,   // Major Healthstone
		// Elixir of Ferocity, Greater Arcane Elixir, Elixir of the Mongoose, Elixir of Greater Defense, Elixir of the Phalanx
		ElixirIds: []int32{250350, 13454, 13452, 13445, 250329},
		ExtraIds:  []int32{10646, 17048}, // Goblin Sapper Charge, Rumsey Rum
	}
}

// feedbackConsumes: the consumables of the tank test.
// FEEDBACK_CONSUMES: "" (the sets of 4 to 16 November: the Paladin has its tank consumables, the Warrior and the Druid
// the consumables of their wowsims tests), "full" (the full threat set of 17 November, the same rules for the three tanks),
// "default" (the wowsims test consumables only). FEEDBACK_CONSUMES_JSON: a ConsumesSpec as JSON, in place of all these.
// FEEDBACK_STATS=1 prints the final stats of the tank.
func feedbackConsumes() *proto.ConsumesSpec {
	if v := os.Getenv("FEEDBACK_CONSUMES_JSON"); v != "" {
		c := &proto.ConsumesSpec{}
		if err := protojson.Unmarshal([]byte(v), c); err != nil {
			panic(err)
		}
		return c
	}
	switch os.Getenv("FEEDBACK_CONSUMES") {
	case "default":
		return DefaultConsumables
	case "full":
		return feedbackFullConsumes
	case "fullsurv": // the survival sets (18 November 2026): the full set and Greater Stoneshield Potion, the same for the three tanks
		c := googleproto.Clone(feedbackFullConsumes).(*proto.ConsumesSpec)
		c.DefensivePotId = 13455
		return c
	}
	return feedbackConsumables()
}

func feedbackPrintStats(raid *proto.Raid) {
	if os.Getenv("FEEDBACK_STATS") == "" {
		return
	}
	res := core.ComputeStats(&proto.ComputeStatsRequest{Raid: raid})
	st := res.RaidStats.Parties[0].Players[0].FinalStats.Stats
	fmt.Printf("STATS str=%.0f agi=%.0f sta=%.0f int=%.0f sp=%.0f holy=%.0f ap=%.0f hit=%.1f crit=%.1f def=%.0f armor=%.0f bv=%.0f\n",
		st[proto.Stat_StatStrength], st[proto.Stat_StatAgility], st[proto.Stat_StatStamina], st[proto.Stat_StatIntellect],
		st[proto.Stat_StatSpellDamage], st[proto.Stat_StatHolyDamage], st[proto.Stat_StatAttackPower], st[proto.Stat_StatHitRating],
		st[proto.Stat_StatCritRating], st[proto.Stat_StatDefenseRating], st[proto.Stat_StatArmor], st[proto.Stat_StatBlockValue])
}

// feedbackFullConsumes: the full threat set of 17 November 2026. The same rules for the three tanks: one flask, one food,
// one potion, one weapon oil or stone, all elixirs that stack, Juju Power and Juju Might, R.O.I.D.S., Dragonbreath Chili,
// an explosive, Rumsey Rum and a Major Healthstone. Each tank takes the item of each kind that gives it the most threat.
// The Paladin choices: Flask of Supreme Power (+150 spell damage), Lobster Stew (+28 spell damage), Major Spellblasting
// Potion, Wizard Oil (Brilliant Wizard Oil until 14 December 2026) and Elixir of Holy Power (+40 Holy damage). Juju Might replaces Winterfall Firewater: the two do not stack.
var feedbackFullConsumes = &proto.ConsumesSpec{
	FlaskId:        13512,  // Flask of Supreme Power
	FoodId:         13933,  // Lobster Stew
	OffensivePotId: 250937, // Major Spellblasting Potion
	MhImbueId:      20750,  // Wizard Oil (14 December 2026, wowsims cda92b2e9: Brilliant Wizard Oil left the sim, logs/consumables_cda92b2e9.log)
	ExplosiveId:    260817, // EZ-Thro Dark Bomb
	ConjuredId:     9421,   // Major Healthstone
	// 28 November 2026 (wowsims dc09e002f0): one elixir for each group, and only the strongest amount of each stat counts.
	// Elixir of Ferocity, Elixir of Greater Defense and the Scrolls of Agility IV, Strength IV and Protection IV give nothing
	// next to Juju Power, R.O.I.D.S., the Mongoose and the Phalanx, thus they are removed (logs/consumables_dc09e002f0.log).
	// Greater Arcane Elixir, Elixir of the Mongoose, Elixir of the Phalanx, Elixir of Holy Power and Gift of Arthas
	ElixirIds: []int32{13454, 13452, 250329, 21546, 9088},
	// Goblin Sapper Charge, Rumsey Rum, Juju Power, Juju Might, R.O.I.D.S. and Dragonbreath Chili
	ExtraIds: []int32{10646, 17048, 12451, 12460, 8410, 12217},
}

// FEEDBACK_SEED: the random seed (default 101). Other seeds measure the noise.
func feedbackSeed() int64 {
	if n, err := strconv.ParseInt(os.Getenv("FEEDBACK_SEED"), 10, 64); err == nil {
		return n
	}
	return 101
}
