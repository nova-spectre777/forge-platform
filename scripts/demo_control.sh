#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../control-go"
exec go run ./cmd/forge-control
