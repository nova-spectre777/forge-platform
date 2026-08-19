#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/plugin-java/build/classes"
rm -rf "$ROOT/plugin-java/build"
mkdir -p "$OUT"
find "$ROOT/plugin-java/src/main/java" "$ROOT/plugin-java/src/test/java" -name '*.java' -print0 | xargs -0 javac --release 21 -d "$OUT"
java -ea -cp "$OUT" dev.forge.plugin.PluginRegistryTest
