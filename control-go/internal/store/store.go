package store

import (
	"errors"
	"sort"
	"sync"

	"forge-control/internal/model"
)

type Store struct {
	mu      sync.RWMutex
	workers map[string]model.Worker
	jobs    map[string]model.Job
}

func New() *Store { return &Store{workers: map[string]model.Worker{}, jobs: map[string]model.Job{}} }

func (s *Store) PutWorker(w model.Worker) error {
	if w.ID == "" {
		return errors.New("worker id required")
	}
	s.mu.Lock()
	defer s.mu.Unlock()
	s.workers[w.ID] = w
	return nil
}
func (s *Store) Workers() []model.Worker {
	s.mu.RLock()
	defer s.mu.RUnlock()
	out := make([]model.Worker, 0, len(s.workers))
	for _, w := range s.workers {
		out = append(out, w)
	}
	sort.Slice(out, func(i, j int) bool { return out[i].ID < out[j].ID })
	return out
}
func (s *Store) PutJob(j model.Job) error {
	if j.ID == "" {
		return errors.New("job id required")
	}
	s.mu.Lock()
	defer s.mu.Unlock()
	s.jobs[j.ID] = j
	return nil
}
func (s *Store) Job(id string) (model.Job, bool) {
	s.mu.RLock()
	defer s.mu.RUnlock()
	j, ok := s.jobs[id]
	return j, ok
}
func (s *Store) Jobs() []model.Job {
	s.mu.RLock()
	defer s.mu.RUnlock()
	out := make([]model.Job, 0, len(s.jobs))
	for _, j := range s.jobs {
		out = append(out, j)
	}
	sort.Slice(out, func(i, j int) bool { return out[i].ID < out[j].ID })
	return out
}
