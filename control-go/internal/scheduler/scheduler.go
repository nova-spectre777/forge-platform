package scheduler

import (
	"errors"
	"strings"

	"forge-control/internal/model"
)

func supports(w model.Worker, capability string) bool {
	if capability == "" || capability == "general" {
		return true
	}
	for _, c := range w.Capabilities {
		if strings.EqualFold(c, capability) || c == "*" {
			return true
		}
	}
	return false
}

func Select(job model.Job, workers []model.Worker) (model.Worker, error) {
	for _, w := range workers {
		if !w.Busy && supports(w, job.Capability) {
			return w, nil
		}
	}
	return model.Worker{}, errors.New("no compatible idle worker")
}
