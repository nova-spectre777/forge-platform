package api

import (
	"bytes"
	"encoding/json"
	"forge-control/internal/model"
	"forge-control/internal/store"
	"net/http"
	"net/http/httptest"
	"testing"
)

func TestCreateJob(t *testing.T) {
	s := store.New()
	_ = s.PutWorker(model.Worker{ID: "w1", Capabilities: []string{"analysis"}})
	h := New(s).Handler()
	body := []byte(`{"name":"Inventory","capability":"analysis","risk":0.2}`)
	req := httptest.NewRequest(http.MethodPost, "/jobs", bytes.NewReader(body))
	rec := httptest.NewRecorder()
	h.ServeHTTP(rec, req)
	if rec.Code != 201 {
		t.Fatalf("status %d body %s", rec.Code, rec.Body.String())
	}
	var j model.Job
	_ = json.Unmarshal(rec.Body.Bytes(), &j)
	if j.Status != "scheduled" || j.WorkerID != "w1" {
		t.Fatalf("unexpected %#v", j)
	}
}
func TestRejectRisk(t *testing.T) {
	h := New(store.New()).Handler()
	req := httptest.NewRequest(http.MethodPost, "/jobs", bytes.NewBufferString(`{"name":"x","risk":2}`))
	rec := httptest.NewRecorder()
	h.ServeHTTP(rec, req)
	if rec.Code != 400 {
		t.Fatalf("want 400 got %d", rec.Code)
	}
}
