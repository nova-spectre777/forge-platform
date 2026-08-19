package scheduler

import (
	"forge-control/internal/model"
	"testing"
)

func TestSelect(t *testing.T) {
	w, err := Select(model.Job{Capability: "typescript"}, []model.Worker{{ID: "py", Capabilities: []string{"python"}}, {ID: "ts", Capabilities: []string{"typescript"}}})
	if err != nil || w.ID != "ts" {
		t.Fatalf("bad selection: %#v %v", w, err)
	}
}
func TestNoWorker(t *testing.T) {
	_, err := Select(model.Job{Capability: "go"}, []model.Worker{{ID: "busy", Busy: true, Capabilities: []string{"go"}}})
	if err == nil {
		t.Fatal("expected error")
	}
}
