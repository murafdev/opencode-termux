#!/usr/bin/env bash
# Apply the pinned dependency overrides to an OpenCode source checkout and
# verify the re-resolved bun.lock.
#
# Usage: apply-dependency-overrides.sh <opencode-src> <bun-1.4.4> <opencode-version>
#
# Versions without `patched_lockfile_sha256` in tools/supply-chain-lock.json
# keep the upstream lockfile untouched, so rollback rebuilds stay reproducible.
# For a version that has it, the upstream lockfile is checked against
# `lockfile_sha256`, tools/patch-opencode-dependency-overrides.py rewrites the
# workspace pins, Bun re-resolves only the lockfile, and the result must match
# `patched_lockfile_sha256` byte for byte. The candidate build and the OSV gate
# both call this, so the scanned graph is the shipped graph.
set -euo pipefail

src="${1:?usage: apply-dependency-overrides.sh <opencode-src> <bun> <version>}"
bun="${2:?usage: apply-dependency-overrides.sh <opencode-src> <bun> <version>}"
version="${3:?usage: apply-dependency-overrides.sh <opencode-src> <bun> <version>}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

test -f "$src/bun.lock"
test -x "$bun"
test "$("$bun" --version)" = 1.4.4

readarray -t pins < <(python3 - "$ROOT/tools/supply-chain-lock.json" "$version" <<'PY'
import json
import sys

pin = json.load(open(sys.argv[1], encoding="utf-8"))["opencode"][sys.argv[2]]
print(pin["lockfile_sha256"])
print(pin.get("patched_lockfile_sha256", ""))
PY
)
pins=("${pins[@]//[[:cntrl:]]/}")
test "${#pins[@]}" -eq 2
upstream_sha256="${pins[0]}"
patched_sha256="${pins[1]}"

printf '%s  %s\n' "$upstream_sha256" "$src/bun.lock" | sha256sum -c -
if [ -z "$patched_sha256" ]; then
  echo "dependency overrides: none pinned for OpenCode $version; keeping the upstream lockfile"
  exit 0
fi

python3 "$ROOT/tools/patch-opencode-dependency-overrides.py" "$src"
(cd "$src" && "$bun" install --lockfile-only --ignore-scripts)
printf '%s  %s\n' "$patched_sha256" "$src/bun.lock" | sha256sum -c -
echo "dependency overrides: re-resolved bun.lock matches the pinned graph for OpenCode $version"
