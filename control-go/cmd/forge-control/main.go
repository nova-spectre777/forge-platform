package main

import (
	"forge-control/internal/api"
	"forge-control/internal/model"
	"forge-control/internal/store"
	"log"
	"net/http"
)

func main() {
	s := store.New()
	_ = s.PutWorker(model.Worker{ID: "local", Capabilities: []string{"general", "analysis", "testing", "python", "typescript", "containers", "ci"}})
	log.Println("forge-control listening on :8087")
	log.Fatal(http.ListenAndServe(":8087", api.New(s).Handler()))
}
