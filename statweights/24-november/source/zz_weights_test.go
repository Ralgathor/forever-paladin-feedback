package cmd

// Stat weights for Sixty Upgrades: central differences with common random numbers (same seed).

import (
	"encoding/json"
	"fmt"
	"os"
	"strconv"
	"sync"
	"testing"

	"google.golang.org/protobuf/encoding/protojson"
	googleProto "google.golang.org/protobuf/proto"

	"github.com/wowsims/forever/sim/core"
	"github.com/wowsims/forever/sim/core/proto"
	"github.com/wowsims/forever/sim/siml"
)

type zwStep struct {
	Key    string          `json:"key"`
	Stats  map[int]float64 `json:"stats"`
	Pseudo map[int]float64 `json:"pseudo"`
	Side   string          `json:"side"` // "both", "down" (value below a cap), "up"
}

type zwOut struct {
	Spec   string                        `json:"spec"`
	Health float64                       `json:"health"`
	HpPerSta float64                     `json:"hp_per_sta"`
	Base   map[string]float64            `json:"base"`
	Rows   map[string]map[string]float64 `json:"rows"` // key -> metric -> per step unit
	Final  []float64                     `json:"final_stats"`
}

func zwMetrics(req *proto.RaidSimRequest) map[string]float64 {
	res := core.RunRaidSim(req)
	if res.Error != nil {
		panic(res.Error.Message)
	}
	p := res.RaidMetrics.Parties[0].Players[0]
	return map[string]float64{"dps": p.Dps.Avg, "tps": p.Threat.Avg, "hps": p.Hps.Avg, "dtps": p.Dtps.Avg, "oom": p.SecondsOomAvg, "dps_sd": p.Dps.Stdev}
}

func zwWith(base *proto.RaidSimRequest, st map[int]float64, ps map[int]float64, sign float64) *proto.RaidSimRequest {
	r := googleProto.Clone(base).(*proto.RaidSimRequest)
	p := r.Raid.Parties[0].Players[0]
	us := &proto.UnitStats{Stats: make([]float64, len(proto.Stat_name)), PseudoStats: make([]float64, len(proto.PseudoStat_name))}
	if p.BonusStats != nil {
		copy(us.Stats, p.BonusStats.Stats)
		copy(us.PseudoStats, p.BonusStats.PseudoStats)
	}
	for k, v := range st {
		us.Stats[k] += sign * v
	}
	for k, v := range ps {
		us.PseudoStats[k] += sign * v
	}
	p.BonusStats = us
	return r
}

func zwLoad(t *testing.T, root, spec string) *proto.RaidSimRequest {
	iters, _ := strconv.Atoi(os.Getenv("ZW_ITERS"))
	if iters == 0 {
		iters = 5000
	}
	opts := &proto.SimOptions{Iterations: int32(iters), RandomSeed: 4242, IsTest: true}
	switch spec {
	case "ret", "shock", "prot":
		sp := map[string]proto.Spec{"ret": proto.Spec_SpecRetributionPaladin, "shock": proto.Spec_SpecRetributionPaladin, "prot": proto.Spec_SpecProtectionPaladin}[spec]
		_, defaults, err := specDefaults(root, sp)
		if err != nil {
			t.Fatal(err)
		}
		s := cloneProto(defaults.Settings)
		if spec == "shock" {
			b, err := siml.ReadFile(root + "/ui/specs/paladin/retribution/builds/holy_shock.siml")
			if err != nil {
				t.Fatal(err)
			}
			siml.LoadBuild(s, b.Settings)
		}
		req, _ := individualSimRequest(s, opts)
		req.Encounter.DurationVariation = 0
		if spec != "prot" {
			name := map[string]string{"ret": "default", "shock": "holy_shock"}[spec]
			req.Raid.Parties[0].Players[0].Rotation = core.GetAplRotation(root+"/ui/specs/paladin/retribution/apls", name).Rotation
		}
		return req
	case "holy":
		var apl proto.APLRotation
		if err := protojson.Unmarshal([]byte(os.Getenv("ZW_HOLY_APL")), &apl); err != nil {
			t.Fatal(err)
		}
		p := core.WithSpec(&proto.Player{
			Name: "Player", Class: proto.Class_ClassPaladin, Race: proto.Race_RaceHuman,
			Equipment:     core.GetGearSet(root+"/ui/specs/paladin/holy/gear_sets", "default").GearSet,
			Consumables:   &proto.ConsumesSpec{FlaskId: 13511}, // Flask of Distilled Wisdom
			Buffs:         core.FullIndividualBuffs,
			TalentsString: "55320015022101251-503020005001",
			Profession1:   proto.Profession_Enchanting,
			Rotation:      &apl,
		}, &proto.Player_HolyPaladin{HolyPaladin: &proto.HolyPaladin{Options: &proto.HolyPaladin_Options{ClassOptions: &proto.PaladinOptions{}}}})
		enc := core.MakeSingleTargetEncounter(0)
		d, _ := strconv.Atoi(os.Getenv("ZW_DUR"))
		if d == 0 {
			d = 180
		}
		enc.Duration = float64(d)
		return &proto.RaidSimRequest{Raid: core.SinglePlayerRaidProto(p, core.FullPartyBuffs, core.FullRaidBuffs, core.FullDebuffs), Encounter: enc, SimOptions: opts}
	}
	t.Fatal("spec")
	return nil
}

func TestZZWeights(t *testing.T) {
	root := "../../.."
	spec := os.Getenv("ZW_SPEC")
	var steps []zwStep
	if err := json.Unmarshal([]byte(os.Getenv("ZW_STEPS")), &steps); err != nil {
		t.Fatal(err)
	}
	base := zwLoad(t, root, spec)
	cs := core.ComputeStats(&proto.ComputeStatsRequest{Raid: base.Raid, Encounter: base.Encounter})
	fs := cs.RaidStats.Parties[0].Players[0].FinalStats.Stats
	out := zwOut{Spec: spec, Health: fs[proto.Stat_StatHealth], Rows: map[string]map[string]float64{}, Final: fs}
	b40 := zwWith(base, map[int]float64{2: 100}, nil, 1)
	cs40 := core.ComputeStats(&proto.ComputeStatsRequest{Raid: b40.Raid, Encounter: b40.Encounter})
	out.HpPerSta = (cs40.RaidStats.Parties[0].Players[0].FinalStats.Stats[proto.Stat_StatHealth] - out.Health) / 100
	out.Base = zwMetrics(base)
	var mu sync.Mutex
	var wg sync.WaitGroup
	sem := make(chan struct{}, 8)
	for _, s := range steps {
		wg.Add(1)
		go func(s zwStep) {
			defer wg.Done()
			sem <- struct{}{}
			defer func() { <-sem }()
			var up, dn map[string]float64
			den := 2.0
			switch s.Side {
			case "down":
				up, dn, den = out.Base, zwMetrics(zwWith(base, s.Stats, s.Pseudo, -1)), 1
			case "up":
				up, dn, den = zwMetrics(zwWith(base, s.Stats, s.Pseudo, 1)), out.Base, 1
			default:
				up, dn = zwMetrics(zwWith(base, s.Stats, s.Pseudo, 1)), zwMetrics(zwWith(base, s.Stats, s.Pseudo, -1))
			}
			row := map[string]float64{}
			for _, m := range []string{"dps", "tps", "hps", "dtps"} {
				row[m] = (up[m] - dn[m]) / den
			}
			mu.Lock()
			out.Rows[s.Key] = row
			mu.Unlock()
		}(s)
	}
	wg.Wait()
	b, _ := json.MarshalIndent(out, "", " ")
	os.WriteFile(os.Getenv("ZW_OUT"), b, 0644)
	fmt.Println(string(b))
}
