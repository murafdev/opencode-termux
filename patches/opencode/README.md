# Upstream OpenCode config-guard patches

These files are **generated artifacts** for proposing the config guards
to upstream OpenCode. They are not applied by the Termux build; the build runs
`tools/patch-opencode-config-guards.py` directly (see
`docs/upstream-opencode-guards.md`).

Generated from `github.com/anomalyco/opencode` at commit
`e78283a2217c8c7501c5b45a4687ab1781f8e8c2` (OpenCode 2.6.7). The anchors are
unchanged from `9399e28ed575268f8fedd04d790b7c32c0352b54` (2.6.0),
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
`68bc26b7da1990ce10ffecfbc1e09eb13aa5d824` (2.1.4), so the same patcher covers
all fifteen releases. These exported diffs target 2.6.7; the frontmatter and
instruction patches are byte-identical to the 2.6.0 exports, and the config
patch differs only in its hunk line offset.

| Patch | Target | Advisory |
|---|---|---|
| `opencode-frontmatter-budget.patch` | `packages/core/src/config/markdown.ts` | GHSA-2883-xcg3-v3hh / CVE-2026-84375 |
| `opencode-instruction-budget.patch` | `packages/core/src/config/plugin/instruction.ts` | GHSA-6j4f-fj2g-mc7p / CVE-2026-102276, GHSA-q2hr-2g5m-vwhr / CVE-2026-102277, GHSA-qhr7-859c-m2p7 / CVE-2026-102278 |
| `opencode-config-normalize-guard.patch` | `packages/core/src/config.ts` | upstream #59684 (startup crash) |

## Regenerate

Always regenerate from the patcher so the patches and the build-time guards
cannot drift apart. Use an unpatched checkout of the pinned commit:

```sh
python3 tools/patch-opencode-config-guards.py /path/to/opencode-checkout \
  --export-patches patches/opencode
```

`--export-patches` refuses to run against a tree that already contains a guard,
and fails if an anchor no longer matches exactly once.

## Verify

```sh
git -C /path/to/opencode-checkout apply --check \
  "$PWD/patches/opencode/opencode-frontmatter-budget.patch" \
  "$PWD/patches/opencode/opencode-instruction-budget.patch" \
  "$PWD/patches/opencode/opencode-config-normalize-guard.patch"
```

All three patches are context-limited to the call sites they change, so they
apply independently. Do not hand-edit them: change the patcher and regenerate.

## Status

Prepared for upstream submission; not yet filed. The PR description, threat
model, and dependency-bump asks live in `docs/upstream-opencode-guards.md`.
