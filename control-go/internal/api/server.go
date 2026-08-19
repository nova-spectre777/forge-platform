package api

import (
	"encoding/json"
	"fmt"
	"net/http"
	"strings"
	"sync/atomic"

	"forge-control/internal/model"
	"forge-control/internal/scheduler"
	"forge-control/internal/store"
)

type Server struct {
	Store *store.Store
	seq   atomic.Uint64
}

func New(s *store.Store) *Server { return &Server{Store: s} }
func writeJSON(w http.ResponseWriter, code int, v any) {
	w.Header().Set("content-type", "application/json")
	w.WriteHeader(code)
	_ = json.NewEncoder(w).Encode(v)
}
func (s *Server) Handler() http.Handler {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /health", func(w http.ResponseWriter, r *http.Request) {
		writeJSON(w, 200, map[string]any{"ok": true, "service": "forge-control"})
	})
	mux.HandleFunc("GET /workers", func(w http.ResponseWriter, r *http.Request) { writeJSON(w, 200, s.Store.Workers()) })
	mux.HandleFunc("POST /workers", s.createWorker)
	mux.HandleFunc("GET /jobs", func(w http.ResponseWriter, r *http.Request) { writeJSON(w, 200, s.Store.Jobs()) })
	mux.HandleFunc("POST /jobs", s.createJob)
	mux.HandleFunc("GET /jobs/", s.getJob)
	return mux
}
func (s *Server) createWorker(w http.ResponseWriter, r *http.Request) {
	var x model.Worker
	if json.NewDecoder(r.Body).Decode(&x) != nil || x.ID == "" {
		writeJSON(w, 400, map[string]string{"error": "invalid worker"})
		return
	}
	if s.Store.PutWorker(x) != nil {
		writeJSON(w, 400, map[string]string{"error": "invalid worker"})
		return
	}
	writeJSON(w, 201, x)
}
func (s *Server) createJob(w http.ResponseWriter, r *http.Request) {
	var x model.Job
	if json.NewDecoder(r.Body).Decode(&x) != nil || strings.TrimSpace(x.Name) == "" {
		writeJSON(w, 400, map[string]string{"error": "invalid job"})
		return
	}
	if x.Risk < 0 || x.Risk > 1 {
		writeJSON(w, 400, map[string]string{"error": "risk must be between 0 and 1"})
		return
	}
	x.ID = fmt.Sprintf("job-%06d", s.seq.Add(1))
	x.Status = "queued"
	if worker, err := scheduler.Select(x, s.Store.Workers()); err == nil {
		x.WorkerID = worker.ID
		x.Status = "scheduled"
	}
	_ = s.Store.PutJob(x)
	writeJSON(w, 201, x)
}
func (s *Server) getJob(w http.ResponseWriter, r *http.Request) {
	id := strings.TrimPrefix(r.URL.Path, "/jobs/")
	if id == "" {
		writeJSON(w, 404, map[string]string{"error": "not found"})
		return
	}
	j, ok := s.Store.Job(id)
	if !ok {
		writeJSON(w, 404, map[string]string{"error": "not found"})
		return
	}
	writeJSON(w, 200, j)
}
