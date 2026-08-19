.PHONY: check cpp go python ts demo

check:
	./scripts/check_all.sh

cpp:
	cmake -S core-cpp -B core-cpp/build && cmake --build core-cpp/build && ctest --test-dir core-cpp/build --output-on-failure

go:
	cd control-go && go test ./...

python:
	PYTHONPATH=planner-python python3 -m unittest discover -s planner-python/tests -p 'test_*.py'

ts:
	cd console-ts && npm run build && npm test

demo:
	PYTHONPATH=planner-python FORGE_SCANNER=core-cpp/build/forge-scan python3 -m forge_planner.cli demo .
