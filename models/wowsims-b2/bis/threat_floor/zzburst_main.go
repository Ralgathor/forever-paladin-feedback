// zzburst writes the threat timelines of the damage specs: cumulative threat on the boss each 0.5 sec, for each iteration.
// The threat of pets is not in the timelines, because pets have their own threat.
// Copy to cmd/zzburst/main.go in a clone with ../../patches/burst-threat.patch, then:
// go run -tags with_db ./cmd/zzburst <jobs.json> <out.json> [iterations]
// Jobs: ../../matched_gear/ec_jobs.json (pre-raid sets, label "both") or dps_jobs_raid.json. The requests are in the dump folder
// of each job, or /tmp/zzdump_u (../../matched_gear/enchants_consumables.py writes it).
package main

import (
	"encoding/json"
	"fmt"
	"os"
	"strconv"

	"github.com/wowsims/forever/sim"
	"github.com/wowsims/forever/sim/core"
	"github.com/wowsims/forever/sim/core/proto"
	"google.golang.org/protobuf/encoding/protojson"
)

type job struct {
	Spec  string            `json:"spec"`
	Label string            `json:"label"`
	Dir   string            `json:"dir"`
	Items []*proto.ItemSpec `json:"items"`
}

func load(dir, spec string) *proto.RaidSimRequest {
	if dir == "" {
		dir = "/tmp/zzdump_u"
	}
	b, err := os.ReadFile(dir + "/Test" + spec + "-Average-Default.json")
	if err != nil {
		panic(err)
	}
	r := &proto.RaidSimRequest{}
	if err := protojson.Unmarshal(b, r); err != nil {
		panic(err)
	}
	return r
}

func main() {
	sim.RegisterAll()
	iters := 2000
	if len(os.Args) > 3 {
		iters, _ = strconv.Atoi(os.Args[3])
	}
	var jobs []job
	b, err := os.ReadFile(os.Args[1])
	if err != nil {
		panic(err)
	}
	if err := json.Unmarshal(b, &jobs); err != nil {
		panic(err)
	}
	out := map[string][][]float64{}
	for _, j := range jobs {
		if j.Label != "both" { // enchants and consumables
			continue
		}
		// The same buffs and debuffs for all specs: those of the Retribution request.
		ret, r := load(j.Dir, "Retribution"), load(j.Dir, j.Spec)
		p := r.Raid.Parties[0].Players[0]
		p.Equipment = &proto.EquipmentSpec{Items: j.Items}
		r.Raid.Buffs, r.Raid.Debuffs = ret.Raid.Buffs, ret.Raid.Debuffs
		r.Raid.Parties[0].Buffs = ret.Raid.Parties[0].Buffs
		p.Buffs = ret.Raid.Parties[0].Players[0].Buffs
		r.Encounter.Duration, r.Encounter.DurationVariation = 180, 0
		r.SimOptions.Iterations, r.SimOptions.RandomSeed = int32(iters), 777
		core.BurstStart()
		res := core.RunRaidSim(r)
		if res.Error != nil {
			panic(res.Error.Message)
		}
		out[j.Spec] = core.BurstTimelines()
		m := res.RaidMetrics.Parties[0].Players[0]
		fmt.Printf("%s: %.0f DPS, %.0f threat per sec\n", j.Spec, m.Dps.Avg, m.Threat.Avg)
	}
	o, _ := json.Marshal(out)
	if err := os.WriteFile(os.Args[2], o, 0644); err != nil {
		panic(err)
	}
}
