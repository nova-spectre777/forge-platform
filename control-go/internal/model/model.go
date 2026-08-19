package model

type Worker struct {
	ID           string   `json:"id"`
	Capabilities []string `json:"capabilities"`
	Busy         bool     `json:"busy"`
}

type Job struct {
	ID         string         `json:"id"`
	Name       string         `json:"name"`
	Capability string         `json:"capability"`
	Risk       float64        `json:"risk"`
	Status     string         `json:"status"`
	WorkerID   string         `json:"worker_id,omitempty"`
	Metadata   map[string]any `json:"metadata,omitempty"`
}
