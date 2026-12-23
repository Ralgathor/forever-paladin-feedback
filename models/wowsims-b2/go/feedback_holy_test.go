package holy

import (
	"fmt"
	"os"
	"strconv"
	"testing"

	"github.com/wowsims/forever/sim/core"
	"github.com/wowsims/forever/sim/core/proto"
	"google.golang.org/protobuf/encoding/protojson"
)

// Holy talent search harness. FEEDBACK_DUR (sec), FEEDBACK_ITER, FEEDBACK_TALENTS, FEEDBACK_DUMMIES (heal targets:
// 1 = one tank, 9 = a group of 10), FEEDBACK_APL (an APLRotation JSON file, default: the wowsims Holy preset), PROPOSE.
// Prints the healing each sec, the mana spent each fight, the healing for each mana point and the time out of mana.
func TestFeedbackHoly(t *testing.T) {
	if os.Getenv("FEEDBACK_DUR") == "" {
		t.Skip()
	}
	dur, _ := strconv.ParseFloat(os.Getenv("FEEDBACK_DUR"), 64)
	talents := StandardTalents
	if v := os.Getenv("FEEDBACK_TALENTS"); v != "" {
		talents = v
	}
	rsr := raidHealingRequest("holy_testing", talents)
	n := 9
	if v := os.Getenv("FEEDBACK_DUMMIES"); v != "" {
		n, _ = strconv.Atoi(v)
	}
	rsr.Raid.TargetDummies = int32(n)
	if v := os.Getenv("FEEDBACK_APL"); v != "" {
		b, err := os.ReadFile(v)
		if err != nil {
			t.Fatal(err)
		}
		rot := &proto.APLRotation{}
		if err := protojson.Unmarshal(b, rot); err != nil {
			t.Fatal(err)
		}
		rsr.Raid.Parties[0].Players[0].Rotation = rot
	}
	rsr.Encounter.Duration = dur
	it := int32(1000)
	if v := os.Getenv("FEEDBACK_ITER"); v != "" {
		x, _ := strconv.Atoi(v)
		it = int32(x)
	}
	rsr.SimOptions = &proto.SimOptions{Iterations: it, RandomSeed: feedbackSeed()}
	if d := os.Getenv("FEEDBACK_DUMP"); d != "" {
		b, _ := protojson.Marshal(rsr)
		os.WriteFile(d, b, 0644)
	}
	res := core.RunRaidSim(rsr)
	if res.Error != nil {
		t.Fatal(res.Error.Message)
	}
	u := res.RaidMetrics.Parties[0].Players[0]
	spent := 0.0
	for _, r := range u.Resources {
		if r.Type == proto.ResourceType_ResourceTypeMana && r.Gain < 0 {
			spent -= r.Gain
		}
	}
	casts := ""
	for _, a := range u.Actions {
		c, h := int32(0), 0.0
		for _, tg := range a.Targets {
			c += tg.Casts
			h += tg.Healing
		}
		if h > 0 {
			casts += fmt.Sprintf(" s%d_%d=%.1f/%.0f", a.Id.GetSpellId(), a.Id.Tag, float64(c)/float64(it), h/float64(it))
		}
	}
	hpm := 0.0
	if spent > 0 {
		hpm = u.Hps.Avg * dur / (spent / float64(it))
	}
	fmt.Printf("RESULT dur=%.0f dummies=%d hps=%.2f spent=%.0f hpm=%.3f tto=%.1f oom=%.1f%s\n", dur, n, u.Hps.Avg,
		spent/float64(it), hpm, u.Tto.Avg, u.SecondsOomAvg, casts)
}

// FEEDBACK_SEED: the random seed (default 101). Other seeds measure the noise.
func feedbackSeed() int64 {
	if n, err := strconv.ParseInt(os.Getenv("FEEDBACK_SEED"), 10, 64); err == nil {
		return n
	}
	return 101
}
