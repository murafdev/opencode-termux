# Deferred hardening

Residual risk accepted in the native Termux release, with the evidence behind
each decision and the trigger that reopens it. The gate that produces these
lists is documented in [`README.md`](./README.md).

The build installs from the upstream pinned lockfile with `--frozen-lockfile`.
Dependency bumps normally land upstream and flow in with the next commit pin.
That is why several entries below are "in range, needs a lockfile refresh"
rather than "blocked".

The one exception is a reachable advisory with a compatible fix that upstream
has not picked up. `tools/patch-opencode-dependency-overrides.py` then forces
the fixed version, Bun re-resolves only the lockfile, and
`scripts/ci/apply-dependency-overrides.sh` requires the result to match
`patched_lockfile_sha256` in `tools/supply-chain-lock.json`. The graph stays
pinned, and the OSV gate scans that same patched lockfile.

| Override | Advisory | From | To | Holders |
|---|---|---|---|---|
| `ws` | GHSA-37g9-w4hg-h9qr, GHSA-25qv-j4h4-x525, GHSA-8862-65x6-997w, GHSA-rx28-c24h-x234, GHSA-w7p6-25gg-jppr (HIGH): memory exhaustion, event-loop stalls, and an uncaught `TypeError` triggered by a WebSocket peer | 8.21.0, 8.22.0 | 8.23.4 | `@opencode/cli` (direct pin), `engine.io-client` (`~8.21.0`), `@effect/platform-node-shared` (`^8.22.0`) |
| `js-yaml` | GHSA-2xrw-5p2q-h55j (HIGH): memory exhaustion through aliases in a sequence key; js-yaml parses project markdown frontmatter, where the 64 KiB guard limits but does not remove the amplification | 3.15.2 | 3.15.3 | `gray-matter` (`^3.13.1`) |

For OpenCode 2.7.0 the re-resolved lockfile differs from upstream only in the
`ws` and `js-yaml` entries: the nested `ws` copies collapse into one 8.23.4
entry, and no other resolution changes. `engine.io-client` declares `~8.21.0`,
so it runs above its declared range; `js-yaml` 3.15.3 is in range. Drop each
override once upstream resolves the fixed version. 2.6.7 shipped `ws` 8.23.1
and `js-yaml` 3.15.2, before these advisories were published on 2026-12-30/31.

The `cross-spawn` 7.1.2 override used for 2.4.6 was dropped in 2.5.1: upstream
moved its catalog pin to 7.1.2, which fixes GHSA-ghv9-86vm-4v8m,
GHSA-m6qr-m48x-3xhh and GHSA-w3gc-668g-rf8f.

Baseline expiry: **2027-01-31**, except `tar` (**2027-01-15**). Re-evaluate on
every upstream version pin as well as at expiry.

## Gated advisories under suppression (3 entries, 24 advisories)

These are the entries in `security/osv-baseline.json`. All are critical/high.

| Package | Advisory | Fix | Holder | Why deferred |
|---|---|---|---|---|
| `zod@3.25.76` | GHSA-mrhx-c7xc-m3w5 (HIGH) | 4.6.6 | `gitlab-ai-provider@6.25.1`: `^3.25.76` | Major-version gap: the provider does not accept zod 4 yet. Reachable in principle by schema validation of an oversized constrained collection; no such input path is known. |
| `tar@7.5.22` | 22 advisories, see below (HIGH) | 8.0.0 | `pacote@21.5.1`: `^7.4.3` | Major-version gap: tar 8 is a new API, and pacote, including 22.0.2, still requires tar 7. Most advisories are blocked by pacote's link filter; crash and memory exhaustion during an install remain. |
| `parse5@7.3.0` | GHSA-wp8c-jm64-5g84 (HIGH) | 8.1.1 | `babel-plugin-jsx-dom-expressions`: `^7.1.2` | Major-version gap, and not reachable: `@opentui/solid` compiles JSX with `generate: "universal"`, which registers no HTML templates, so the markup validator never runs. parse5 only parses one constant document when the plugin loads. |

### `tar@7.5.22` reachability

OpenCode reaches tar only when it installs an npm package (plugins, LSP
servers): `@opencode/util` `npm.ts` runs `@npmcli/arborist` `reify()` with
`ignoreScripts: true`, which unpacks each tarball with `pacote` `tar.x()`. The
direct `pacote` calls in `npm.ts` (`manifest`, `resolve`, `GitFetcher.resolve`)
read metadata and unpack nothing. `node-gyp`, the other tar holder in the
closure, only runs from install scripts, which are disabled.

`pacote`'s extract filter returns `false` for every entry whose type ends in
`Link`. In tar 7.5.22 (`parse.js`) a filtered entry is marked ignored, emitted
as `ignoredEntry`, and drained; the unpacker's `entry` handler and its path
reservations (`unpack.js`) never see it.

| Group | Advisories | Status in OpenCode |
|---|---|---|
| Symlink/hardlink escapes, link depth amplification, link deadlock, link path injection | 3wwj, 4pf9, 6wwr, gvrf, hqgx, jmj2, mhqm, xm6h, 98v3, ffhw, 343g, 5qxq | Blocked: link entries never reach the unpacker. |
| Header-parsing differentials (PAX newline, framing, NUL truncation) | mpg7, qv2w, rgjp, wpwg | Contained: tar still rejects `..` and absolute paths, so a forged name stays inside the package's own folder, and npm's integrity hash covers the whole tarball. The mpg7 code execution needs Windows and a postinstall script. |
| Sync-only and re-pack bugs | 25mm, ph3c | Not on the path: pacote extracts asynchronously and never re-packs a downloaded tarball. |
| Crash and memory exhaustion while unpacking | 72fp, 7c32, 9hmx, 9239 | **Reachable.** A malicious package can crash or exhaust memory during its own install. It cannot write outside its folder or run code. |

Reopen when pacote accepts tar 8, when a tar 7 release fixes the reachable
four, or at the short expiry, whichever comes first. Porting pacote's
`tar.x()` stream pipe and `tar.c()` pack call to tar 8 inside the build is the
fallback if upstream stays on tar 7.

The `domutils` suppression added for 2.6.7 was removed in 2.7.0: upstream
dropped `htmlparser2`, its only holder, together with the `webfetch` tool.

The 2.7.0 lockfile keeps the nine other suppressions cleared that 2.2.2
resolved: `seroval`, both `brace-expansion` copies, `http-cache-semantics`,
`js-yaml`, both `undici` copies, and the workspace/MCP `zod` copies still
resolve to fixed releases. The fix column is the release that removes the
advisory. The two picomatch suppressions added for 2.3.2 were removed after
GHSA-fc5q-39xc-vjpf was withdrawn on 2026-11-18.

## Below-threshold advisories (11 entries, 20 advisories)

The 2.7.0 production closure has 21 findings in scope below the critical/high
gate (16 moderate, 5 low; the `semver` advisory counts once per copy). They are
listed here so a future lockfile refresh does not silently carry them forward.

| Package | Advisory | Fix | Holder | Why deferred |
|---|---|---|---|---|
| `glob@13.0.5` | GHSA-3g3m-2fjr-6pw4 (MODERATE) | 13.0.7 | `@opencode/util`: `13.0.5` (exact) | AbortSignal cancellation bypass in glob traversal. In range for the other `^13` holders, but upstream pins the exact version. |
| `glob@13.0.5` | GHSA-qxr8-q827-836c (MODERATE) | 14.0.6 | `@opencode/util`: `13.0.5` (exact) | `ignore` patterns skip the brace-expansion limit applied to `pattern`; major-version gap. |
| `glob@13.0.5` | GHSA-ph72-6qx5-m2gq (MODERATE), GHSA-w4g8-mp59-hhc3 (LOW) | 15.0.5, 15.0.14 | `@opencode/util`: `13.0.5` (exact) | `ignore` patterns can miss children or hide siblings; major-version gap. New in 2.7.0. |
| `minimatch@10.2.5` | GHSA-g3hv-75wg-m249 (MODERATE) | 11.0.1 | `glob`, `@npmcli/arborist`: `^10` | Denial of service via globparts amplification; major-version gap. |
| `minimatch@10.2.5` | GHSA-c859-jr93-m5j4 (MODERATE) | 11.0.8 | `glob`, `@npmcli/arborist`: `^10` | `minimatch.escape()` output can match more or less than the literal input; major-version gap. |
| `postcss-selector-parser@7.1.6` | GHSA-67xj-gfww-g738 (MODERATE) | 7.1.8 | `@npmcli/query`: `^7.0.0` | Quadratic time in selector parsing, used by `@npmcli/arborist` dependency queries. Fix is in range and arrives with an upstream lockfile refresh. New in 2.6.7. |
| `semver@6.3.1` | GHSA-rfgr-cjwv-66j6 (MODERATE) | 6.3.2 | `@babel/core`, `@babel/helper-compilation-targets`, `@babel/helper-create-class-features-plugin`: `^6.3.1` | ReDoS in range parsing. Ranges come from package metadata, not user input; the fix is in range and arrives with an upstream lockfile refresh. New in 2.6.0. |
| `semver@7.8.5` | GHSA-rfgr-cjwv-66j6 (MODERATE) | 7.8.6 | `@npmcli/*`, `npm-package-arg`, `npm-pick-manifest`, `node-gyp`: `^7.x` | Same ReDoS, on the plugin-install path; reachable only through a hostile package manifest. Fix is in range. New in 2.6.0. |
| `tar@7.5.22` | GHSA-p96f-8xj2-g85p (MODERATE) | 8.0.0 | `pacote`: `^7.4.3` | Metadata/body smuggling through a re-applied PAX size; same tar 8 gap as the gated tar entry above. |
| `tar@7.5.22` | GHSA-5mp5-f8vr-fwgg, GHSA-8282-h5g3-523j, GHSA-844h-fxvq-x544, GHSA-p4w4-63wp-74wq, GHSA-qm2x-gh7j-rqqf (MODERATE), GHSA-2h56-6pjq-xv8m, GHSA-9pfw-68pj-348w, GHSA-hjrx-998g-jwmr (LOW) | 8.0.3 to 8.1.6 | `pacote`: `^7.4.3` | Header-parsing differentials against other tar tools; contained like the gated group above. Published 2026-12-29. |
| `tar@7.5.22` | GHSA-5vw7-xqq4-x9hg, GHSA-fv35-hr65-fh5c (MODERATE), GHSA-q375-c72j-q2hj (LOW) | 8.0.0 to 8.2.1 | `pacote`: `^7.4.3` | Quadratic CPU on header re-encode (5vw7) or extraction (fv35), and a Windows-only packing bypass (q375). Only fv35 is on the extraction path; it can slow a malicious package's own install. Published 2026-12-29/30. |

The gate still scans for moderate/low findings on every run so a future pin
cannot silently reintroduce one.

## Bun runtime hardening (RELRO / BIND_NOW)

Measured on the shipped 2.2.x candidate and on the hash-pinned Android Bun
1.4.4 runtime it is built from:

| Property | Result |
|---|---|
| ELF type | `ET_DYN` (PIE), AArch64 |
| `PT_GNU_RELRO` | absent |
| `DT_FLAGS` / `DT_FLAGS_1` BIND_NOW | not set |
| `PT_GNU_STACK` | `RW` (NX stack, correct) |

`bun build --compile` produces the final binary from the Bun executable, so the
compiled `opencode` inherits these program headers; both the shipped 2.2.x
candidate and the Bun 1.4.4 runtime were measured to lack RELRO and BIND_NOW.
Without them the GOT/PLT stays writable after relocation, which makes a
hypothetical memory-corruption bug cheaper to exploit.

This is hardening, not a known vulnerability, and it is deferred because:

- fixing it requires rebuilding Bun with `-Wl,-z,relro,-z,now` and re-validating
  the Android transplant, which is a toolchain change, not a source patch;
- the build consumes a hash-pinned Bun release (`tools/supply-chain-lock.json`),
  so a local relink would break the pin and the reproducibility contract;
- post-link edits to program headers are unsafe: adding a RELRO segment without
  rewriting the dynamic section and relocations can corrupt the binary and would
  make its digest unreproducible.

Upstream ask: ship Android AArch64 Bun release binaries linked with full RELRO
and BIND_NOW (NX stack is already correct). Once a pinned Bun release carries
them, the `opencode` binary inherits the property with no fork-side change.

Check locally with any ELF reader, for example:

```sh
readelf -lW opencode | grep -E 'GNU_RELRO|GNU_STACK'
readelf -dW opencode | grep -E 'BIND_NOW|FLAGS'
```

## Out of scope

- **`@opencode/app` (desktop/web).** Not shipped in the Termux CLI package. Its
  closure now carries `dompurify@3.4.17` and `katex@0.18.11`; it still needs its
  own gate. Tracking it here would mask findings that cannot affect the CLI.
- **Install-time npm tooling.** `@npmcli/arborist` is bundled and runs during
  plugin/package installation and updates; `node-gyp` is spawned only when a
  native dependency is built. Neither runs at startup. Their findings are the
  install-path rows above, which are suppressed only where the advisory is
  critical/high and cannot be fixed in the pinned graph.
- **Bun's embedded third-party code.** The Android Bun runtime contains its own
  `thirdparty/undici` (resolved for bare `undici` imports) and other vendored
  libraries. OSV sees the npm graph, not the runtime binary, so this code is not
  represented in the findings above; its version and fixes belong to Bun
  upstream. Under Bun, bare `undici` imports resolve to the builtin, so the npm
  copies in the closure only matter if the same code runs under Node.
- **Termux system packages** installed via `pkg`/`apt`, which OSV does not scan
  here.
