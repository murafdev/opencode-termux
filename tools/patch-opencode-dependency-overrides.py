#!/usr/bin/env python3
"""Force reachable vulnerable dependencies of the pinned OpenCode source to a fixed version.

OpenCode pins ``ws`` 8.21.0 directly (``packages/cli`` and
``packages/simulation``), and ``engine.io-client`` (``~8.21.0``) and
``@effect/platform-node-shared`` (``^8.22.0``) pull 8.21.0 and 8.22.0. Both
versions are affected by GHSA-37g9-w4hg-h9qr: unbounded automatic pong
responses exhaust memory. The fix is in ws 8.23.0, within the same major line.

OpenCode also pins ``cross-spawn`` 7.0.6 in the root workspace catalog. Its
Windows ``cmd.exe`` escaping advisories are fixed in 7.1.x; 7.1.2 changes only
that Windows branch and keeps the same dependencies.

A root ``overrides`` entry forces every listed package in the graph to the
fixed version, and the direct workspace and catalog pins are moved to the same
version so they agree with it. The build then re-resolves ``bun.lock``. That is still a pinned
graph, not a live one: the caller must compare the regenerated lockfile with
``patched_lockfile_sha256`` in ``tools/supply-chain-lock.json`` before the
``--frozen-lockfile`` install. Any other change in resolution fails the build.

Every edit asserts the value it replaces, so an upstream change fails the build
instead of silently dropping the override. Re-running is a no-op.
"""

import argparse
import json
from pathlib import Path

# name -> (fixed version, advisories it closes)
OVERRIDES = {
    "ws": ("8.23.1", ["GHSA-37g9-w4hg-h9qr"]),
    "cross-spawn": ("7.1.2", ["GHSA-ghv9-86vm-4v8m", "GHSA-m6qr-m48x-3xhh", "GHSA-w3gc-668g-rf8f"]),
}

# root workspaces.catalog -> {dependency: vulnerable pin it must currently have}
CATALOG_PINS = {
    "cross-spawn": "7.0.6",
}

# workspace package.json -> {dependency: vulnerable pin it must currently have}
DIRECT_PINS = {
    "packages/cli/package.json": {"ws": "8.21.0"},
    "packages/simulation/package.json": {"ws": "8.21.0"},
}

DEPENDENCY_FIELDS = ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies")


def fail(message: str) -> None:
    raise SystemExit(f"patch-opencode-dependency-overrides: {message}")


def load(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"cannot read {path}: {exc}")
    if not isinstance(data, dict):
        fail(f"{path} must contain a JSON object")
    return data


def save(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def patch_root(src: Path) -> bool:
    path = src / "package.json"
    data = load(path)
    overrides = data.get("overrides")
    if not isinstance(overrides, dict):
        fail(f"{path} has no 'overrides' object")
    changed = False
    for name, (version, _) in OVERRIDES.items():
        current = overrides.get(name)
        if current == version:
            continue
        if current is not None:
            fail(f"{path} already overrides {name} to {current!r}; review before forcing {version}")
        overrides[name] = version
        changed = True
    catalog = (data.get("workspaces") or {}).get("catalog")
    if CATALOG_PINS and not isinstance(catalog, dict):
        fail(f"{path} has no 'workspaces.catalog' object")
    for name, vulnerable in CATALOG_PINS.items():
        fixed = OVERRIDES[name][0]
        current = catalog.get(name)
        if current == fixed:
            continue
        if current != vulnerable:
            fail(f"{path} catalog pins {name} {current!r}, expected {vulnerable!r}; review the override")
        catalog[name] = fixed
        changed = True
    if changed:
        save(path, data)
    return changed


def patch_direct(src: Path) -> bool:
    changed = False
    for relative, pins in DIRECT_PINS.items():
        path = src / relative
        data = load(path)
        file_changed = False
        for name, vulnerable in pins.items():
            fixed = OVERRIDES[name][0]
            fields = [field for field in DEPENDENCY_FIELDS if name in (data.get(field) or {})]
            if len(fields) != 1:
                fail(f"{path} must declare {name} in exactly one dependency field, found {fields}")
            deps = data[fields[0]]
            if deps[name] == fixed:
                continue
            if deps[name] != vulnerable:
                fail(f"{path} pins {name} {deps[name]!r}, expected {vulnerable!r}; review the override")
            deps[name] = fixed
            file_changed = True
        if file_changed:
            save(path, data)
            changed = True
    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("src", type=Path, help="OpenCode source checkout")
    args = parser.parse_args()
    if not (args.src / "bun.lock").is_file():
        fail(f"{args.src} is not an OpenCode checkout (no bun.lock)")
    changed = patch_root(args.src) | patch_direct(args.src)
    for name, (version, advisories) in OVERRIDES.items():
        print(f"patch-opencode-dependency-overrides: {name} -> {version} ({', '.join(advisories)})")
    if not changed:
        print("patch-opencode-dependency-overrides: already applied")


if __name__ == "__main__":
    main()
