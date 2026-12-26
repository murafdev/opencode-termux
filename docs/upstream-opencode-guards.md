# Upstreaming the OpenCode config guards

Status: **prepared, not filed.** These guards ship in the Termux build from
`tools/patch-opencode-config-guards.py`; the patches under `patches/opencode/`
are the same diffs exported for upstream review.

Target: `github.com/anomalyco/opencode`, default branch `dev`, based on commit
`e78283a2217c8c7501c5b45a4687ab1781f8e8c2` (OpenCode 2.6.7). All three anchors
are unchanged from `9399e28ed575268f8fedd04d790b7c32c0352b54` (2.6.0),
`d98c6c183c72d0f9aa66108721b2a27c04936df2` (2.5.1),
`9f37636147b5426080bb14cac524cca7ca71f116` (2.4.6),
`891bb1ba27226896e237752663fa4d9e5067ed1d` (2.4.5),
`4e517ca4987fd57daffef1b47dd16c31c165b114` (2.4.3),
`fc31a485317970bcf6be7b431a9830aaef875731` (2.4.2),
`6f0514052a3c859894ad01bb14cc14dda1e44b96` (2.4.1),
`c0ad18b402eb2827fc1ee71c171b1177b3fc02d1` (2.3.2),
`a6b15d33daf6ab7d35569f6d711fdb630b9f04e7` (2.3.0),
`fedc6f208aa2bd54c1019227214568083f6380ad` (2.2.7),
`9bbb8ce18c80f099e0e448775f59d965ead40a21` (2.2.5),
`098aa7fd6e02b03d6fc410f0b052038c7d4c5e81` (2.2.2),
`1097e2668b1e08ad63bdf0b1c4860b9bc01e420c` (2.2.0), and
`68bc26b7da1990ce10ffecfbc1e09eb13aa5d824` (2.1.4), so one patcher covers all
fifteen releases.

| Path | Advisory | Severity |
|---|---|---|
| `packages/core/src/config/markdown.ts` | GHSA-2883-xcg3-v3hh / CVE-2026-84375 | HIGH |
| `packages/core/src/config/plugin/instruction.ts` | GHSA-6j4f-fj2g-mc7p / CVE-2026-102276 | HIGH |
| `packages/core/src/config/plugin/instruction.ts` | GHSA-q2hr-2g5m-vwhr / CVE-2026-102277 | MODERATE |
| `packages/core/src/config/plugin/instruction.ts` | GHSA-qhr7-859c-m2p7 / CVE-2026-102278 | HIGH |
| `packages/core/src/config.ts` | upstream #59684 (startup crash) | HIGH |

## Threat model

`opencode` parses project-controlled configuration during startup, before the
user types anything:

- `**/*.md` frontmatter for project agents, commands, and skills, parsed by
  `gray-matter` -> `js-yaml`;
- the `instructions` list from project config, expanded through
  `minimatch` -> `brace-expansion`.

Cloning an untrusted repository and running `opencode` inside it therefore hands
the repository author two CPU-exhaustion primitives. Impact is denial of
service: startup hangs or burns CPU proportional to crafted input, not code
execution or data exfiltration. It is still a routine "clone and run" path,
which is why it is worth bounding in the parser call sites.

A third path is a failure-isolation bug rather than a parsing budget.
`canonical()` in `config/normalize.ts` unwraps its schema result with
`Option.getOrThrow`, so one V1 entry that fails migration aborts the whole
config load. A single malformed `command`, `agent`, legacy `mcp`, or `provider`
entry then turns every request into a 500 and the TUI cannot start (upstream
#59684). The reporter's legacy MCP server connected normally on 2.1.4 and
crashed 2.2.0 on startup.

## What the patch does

The parsing guards are additive, bounded far above real-world configs, and sit
at the call site so they keep working if the dependency is patched, re-vendored,
or replaced.

### Frontmatter budget (`markdown.ts`)

`parse()` calls `frontmatterBudget(content)` before `matter(content, ...)`:

| Limit | Value | Rationale |
|---|---|---|
| Frontmatter size | 64 KiB | Larger than any real agent/command/skill header by orders of magnitude |
| `<<` merge keys | 32 | Amplification vector in CVE-2026-84375 |

Violations throw `Error("frontmatter exceeds ...")`. A file whose frontmatter
is hostile is unusable as an agent/command/skill definition anyway, so failing
that one file loudly is preferable to silently ignoring it.

### Instruction-glob budget (`instruction.ts`)

The `match()` helper calls `unsafeInstructionPattern()` before glob expansion:

| Limit | Value |
|---|---|
| Pattern length | 1024 chars |
| Brace nesting depth | 8 |
| Brace groups | 32 |
| Commas inside braces | 32 |
| Cartesian expansion product | 256 |
| Numeric-range span | 4096 |

A rejected pattern is skipped and logged at debug level (`reason:
"expansion-budget"`) with a 64-character prefix and its length; the remaining
instruction sources still load. That asymmetry is deliberate: one bad entry in a
list should not discard the whole list, whereas a bad frontmatter block belongs
to exactly one file.

Absolute paths (including `~/...`) are scanned by basename with the directory as
`cwd`, so the guard checks the same segment that is globbed there.

### Config-normalization guard (`config.ts`)

`parseInfo()` wraps `ConfigNormalize.normalize(input)` in `try/catch`. A throw
is treated exactly like a document that fails final validation: the loader logs
a `configuration normalization diagnostic` with `kind: "invalid"` and skips
that source. The remaining config layers still load, so one bad entry costs
that entry instead of the whole process.

This is a fallback, not a migration fix: the skipped source is reported, so the
user can correct the entry. The alternative is a crash loop in which no config
loads at all.

## Reproduction

Before the patch, in a scratch repository:

```sh
mkdir -p .opencode/agent

# 1) Frontmatter amplification: repeated empty merge sources.
python3 - <<'PY'
lines = ["---"] + ["<<: {}"] * 200_000 + ["---", "body"]
open(".opencode/agent/merge.md", "w").write("\n".join(lines))
PY

# 2) Glob amplification: exponential brace groups.
printf '{"instructions": ["%s"]}\n' \
  "$(python3 -c 'print("{a,b}" * 16)')" > opencode.json

# 3) Startup crash: keep a V1 config with a `command`, `agent`, legacy `mcp`,
#    or `provider` entry that passes V1 decoding but fails V2 normalization.
#    #59684 hit this with a legacy MCP server that worked on 2.1.4.
```

`opencode` then stalls during config load. After the patch, (1) fails fast with
a frontmatter budget error, (2) logs the skipped pattern and starts normally,
and (3) logs `rejected configuration that failed normalization` and starts
without that source instead of returning 500 on every request.

## Verification performed

- `python3 tools/patch-opencode-config-guards.py --selftest` exercises both
  parsing guards with Node: normal frontmatter and globs pass; 33 merge keys, an
  oversized block, deep nesting, expansion flood, oversized patterns, and huge
  numeric ranges are rejected.
- Applied against the real pinned 2.1.4, 2.2.0, 2.2.2, 2.2.5, 2.2.7, 2.3.0,
  2.3.2, 2.4.1, 2.4.2, 2.4.3, 2.4.5, 2.4.6, 2.5.1, 2.6.0, and 2.6.7 sources: +20 lines in
  `markdown.ts`, +58 lines in `instruction.ts`, +21 net lines in `config.ts`;
  `node --check` (after type stripping) passes on all three files for all
  fifteen releases. The 2.6.7 frontmatter and instruction exports are
  byte-identical to 2.6.0; the config patch differs only in its hunk line
  offset.
- Real-world inputs (agent/command/skill frontmatter and instruction globs,
  including nested and numeric-range globs) parse byte-identically before and
  after the guard.
- `tests/unit/config-guards.bats` covers idempotent application, anchor drift,
  patch export, and the normalization-guard marker.

## Ready-to-paste PR

Start from the pinned commit in a fork, apply the generated patches, and push a
branch:

```sh
git clone https://github.com/<you>/opencode && cd opencode
git checkout -b fix/config-guards 9f37636147b5426080bb14cac524cca7ca71f116
git apply /path/to/patches/opencode/opencode-frontmatter-budget.patch \
          /path/to/patches/opencode/opencode-instruction-budget.patch \
          /path/to/patches/opencode/opencode-config-normalize-guard.patch
git commit -am "fix(config): bound project-controlled parsing and isolate normalization failures"
git push origin fix/config-guards
```

Then open against `dev`, saving the fenced block below as
`/tmp/opencode-config-guards.md` first:

```sh
gh pr create --repo anomalyco/opencode --base dev \
  --title "fix(config): bound project-controlled parsing and isolate normalization failures" \
  --body-file /tmp/opencode-config-guards.md
```

````markdown
## Summary

Bounds two project-controlled parsing paths that can exhaust CPU during startup,
and isolates a third failure that aborts startup outright:

- markdown frontmatter (`gray-matter` -> `js-yaml`), GHSA-2883-xcg3-v3hh / CVE-2026-84375;
- the `instructions` glob list (`minimatch` -> `brace-expansion`),
  GHSA-6j4f-fj2g-mc7p / CVE-2026-102276, GHSA-q2hr-2g5m-vwhr / CVE-2026-102277,
  GHSA-qhr7-859c-m2p7 / CVE-2026-102278;
- `Config.parseInfo` -> `ConfigNormalize.normalize`, which currently throws out
  of `canonical()` and turns a single bad V1 entry into a 500 on every request
  (#59684).

Opening an untrusted checkout currently lets the repository author hang startup.
The guards bound that work at the call sites, so they remain effective even
after the underlying packages are upgraded.

## What changed

- `packages/core/src/config/markdown.ts`: reject frontmatter larger than 64 KiB
  or with more than 32 `<<` merge keys before calling `gray-matter`.
- `packages/core/src/config/plugin/instruction.ts`: skip an instruction pattern
  that exceeds 1024 chars, 8 brace levels, 32 groups, 32 in-brace commas, an
  expansion product of 256, or a numeric-range span of 4096. The skip is logged
  at debug level and other patterns still load.
- `packages/core/src/config.ts`: catch a throwing `ConfigNormalize.normalize()`
  and treat it exactly like a document that fails final validation: log a
  diagnostic and skip that source. One malformed `command`, `agent`, legacy
  `mcp`, or `provider` entry no longer aborts config load.

Both limits are far above real configurations. No config format, API, or output
of well-formed input changes.

## Tests

- `--selftest` in the patch generation script (Node) covers accept/reject cases
  for both parsing guards, including 33 merge keys, oversized frontmatter, deep
  nesting, expansion floods, and `{1..1000000}`.
- Applied to 2.1.4, 2.2.0, 2.2.2, 2.2.5, 2.2.7, 2.3.0, 2.3.2, 2.4.1, 2.4.2,
  2.4.3, 2.4.5, 2.4.6, 2.5.1, 2.6.0, and 2.6.7: normal agent/command/skill frontmatter and instruction globs parse
  identically before and after.
- `node --check` passes on all three patched files for all fifteen releases.

## Notes

These are defense-in-depth bounds, not a replacement for dependency upgrades.
`gray-matter` already allows `js-yaml@^3.13.1` (3.15.2 fixes CVE-2026-84375), and
the installed `minimatch@8.0.7` / `minimatch@10.2.5` already allow fixed
`brace-expansion` releases (`^2.0.1` / `^5.0.5`), so a lockfile refresh clears
those advisories. Keeping the input budget means a future parser regression
cannot reintroduce the same denial of service.
````

## Dependency-bump asks

These were the smaller, separate PRs upstream at the time of 2.2.0. The 2.6.7
lockfile resolves every row except the transitive `zod@3.25.76` copy held by
`gitlab-ai-provider@6.25.1`.

| Package | Pinned (2.2.0) | Fixed | Constraint | 2.6.7 status |
|---|---|---|---|---|
| `js-yaml` | 3.15.1 | 3.15.2 | `gray-matter@4.0.3`: `^3.13.1` | resolved (3.15.2) |
| `brace-expansion` | 2.1.4 | 2.1.7 | `minimatch@8.0.7`: `^2.0.1` | not in the 2.6.7 closure (`minimatch@8` dropped) |
| `brace-expansion` | 5.0.9 | 5.0.12 | `minimatch@10.2.5`: `^5.0.5` | resolved (5.0.12) |
| `seroval` | 1.5.6 | 1.6.3 | `solid-js@1.9.15`: `~1.5.4` | resolved (1.6.11) |
| `undici` | 6.28.0 | 6.29.1 | `node-gyp@12.4.0`: `^6.25.0` | resolved (6.29.1) |
| `undici` | 8.11.2 | 8.12.2 | `@effect/platform-node@4.0.1`: `^8.11.2` | resolved (8.12.3) |
| `zod` | 3.25.76 | 4.6.6 | `gitlab-ai-provider@6.25.1`: `^3.25.76` | still open |
| `zod` | 4.1.8 / 4.4.3 | 4.6.6 | workspace `catalog:`, `@modelcontextprotocol/client@2.3.1`: `^4.2.0` | resolved (4.6.7) |
| `http-cache-semantics` | 4.2.0 | none | `@npmcli/arborist` (plugin install) | not in the gated 2.6.7 closure (4.3.0 present) |

The baseline suppresses `zod@3.25.76` (expiry `2027-01-31`), since 2.4.5
`tar@7.5.22` (short expiry `2027-01-15`), and since 2.6.7 the unreachable
`domutils@3.2.2` and `parse5@7.3.0` (expiry `2027-01-31`); `ws` is fixed by a pinned build
override. The `cross-spawn` override added for 2.4.6 was dropped in 2.5.1,
which ships the fixed 7.1.2 upstream. See
`security/README.md` for the policy and `security/deferred-hardening.md` for the
reachability analysis. The `picomatch` advisory
was withdrawn on 2026-11-18 and its two suppressions were removed. The gate
reports 26 suppressed in-scope advisories and twelve below-threshold
`domutils`/`glob`/`minimatch`/`postcss-selector-parser`/`semver`/`tar` moderate
findings for 2.6.7.

## Why not pin dependencies in the Termux build

The native build installs with `--frozen-lockfile` against the pinned upstream
commit. Adding a `bun.lock` override or a post-install `node_modules` patch
would replace the reviewed dependency graph with a live resolution, so the
guard is applied to source instead. The same reasoning is documented at the top
of `tools/patch-opencode-config-guards.py`.

## Maintenance

The patcher requires each anchor to match exactly once. If upstream refactors
either call site, the build fails with a drift message instead of silently
shipping unguarded code. After changing a guard:

```sh
python3 tools/patch-opencode-config-guards.py --selftest
python3 tools/patch-opencode-config-guards.py /path/to/opencode-checkout \
  --export-patches patches/opencode
git -C /path/to/opencode-checkout apply --check \
  "$PWD"/patches/opencode/*.patch
```

Then update this document and resubmit.
