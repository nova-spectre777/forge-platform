#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "[1/6] C++20 core"
cmake -S core-cpp -B core-cpp/build >/dev/null
cmake --build core-cpp/build --parallel 2 >/dev/null
ctest --test-dir core-cpp/build --output-on-failure

echo "[2/6] Python planner + C++ contract"
PYTHONPATH=planner-python FORGE_SCANNER="$ROOT/core-cpp/build/forge-scan" python3 -m unittest discover -s planner-python/tests -p 'test_*.py'

echo "[3/6] Go control plane"
(cd control-go && go test ./...)

echo "[4/6] TypeScript console"
(cd console-ts && npm run build >/dev/null && npm test)

echo "[5/6] Java plugin SDK"
"$ROOT/scripts/test_java.sh"

echo "[6/6] End-to-end plan generation"
PYTHONPATH=planner-python FORGE_SCANNER="$ROOT/core-cpp/build/forge-scan" python3 -m forge_planner.cli plan "$ROOT" --goal "Modernize this polyglot repository safely" > /tmp/forge-plan.json
python3 - <<'PY2'
import json
p=json.load(open('/tmp/forge-plan.json'))
assert p['tasks'], 'plan must contain tasks'
assert 0 <= p['risk_score'] <= 1
print(f"integration: {len(p['tasks'])} tasks, risk={p['risk_score']}, languages={list(p['repository']['languages'])}")
PY2

echo "FORGE verification complete"
