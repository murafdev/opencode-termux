# OpenCode 2.4.3 for Termux — Bun 1.4.4 build

OpenCode `2.4.3` on Android/aarch64 Bionic with Bun 1.4.4 and OpenTUI 0.9.9. No PRoot or glibc.

```sh
curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.3/install.sh | sh
```

Reported version: `opencode v2.4.3`. The installer keeps chats, sign-ins, and configuration.

## What changed

- OpenCode updated to `2.4.3` from pinned commit `4e517ca4987fd57daffef1b47dd16c31c165b114`.
- OpenTUI updated to `0.9.9`, built with Zig `0.17.1`. The Bionic guards and TLSDESC shim were re-verified; the Android build ships only `libopentui.so`.
- The binary was built in GitHub Actions as a 750-module source graph and transplanted onto the hash-verified Android Bun 1.4.4 runtime.
- OSV: 489 packages, the existing `zod@3.25.76` suppression, and four below-threshold `glob`/`minimatch` findings. The picomatch advisory was withdrawn as not a security issue.
- The native `opencode upgrade` guard points at this release; `opencode uninstall` keeps user data.

## Notable upstream changes

- TUI: experimental **Find in session** (`experimental["session-find"]: true`, then `<leader>f`, `super+f`, or `/find`), theme-colored text selections, and consistent provider ordering.
- Markdown agent files now accept an optional `name` frontmatter field for the agent ID.
- MCP OAuth/pooling fixes, CLI/PTY cleanup fixes, and more reliable built-in tools and Code Mode calls.
- Request bodies sent to OpenCode endpoints are gzip-compressed.

Release assets are signed with cosign keyless signing; `install.sh` verifies the signature when `cosign` is installed and `OPENCODE_REQUIRE_SIGNATURE=1` makes it mandatory.

## Rollback

- [2.4.2](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.2): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.2/install.sh | sh`
- [2.4.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.1): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.1/install.sh | sh`
- [2.3.2](https://github.com/murafdev/opencode-termux/releases/tag/v2.3.2): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.3.2/install.sh | sh`
- [2.3.0](https://github.com/murafdev/opencode-termux/releases/tag/v2.3.0-bun144.1): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.3.0-bun144.1/install.sh | sh`
- [2.2.7](https://github.com/murafdev/opencode-termux/releases/tag/v2.2.7-bun144.1): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.2.7-bun144.1/install.sh | sh`
- [2.2.5](https://github.com/murafdev/opencode-termux/releases/tag/v2.2.5-bun144.1): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.2.5-bun144.1/install.sh | sh`
- [2.2.2](https://github.com/murafdev/opencode-termux/releases/tag/v2.2.2-bun144.1): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.2.2-bun144.1/install.sh | sh`
- [2.2.0](https://github.com/murafdev/opencode-termux/releases/tag/v2.2.0-bun144.1): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.2.0-bun144.1/install.sh | sh`
- [2.1.4](https://github.com/murafdev/opencode-termux/releases/tag/v2.1.4-bun144.2): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.1.4-bun144.2/install.sh | sh`
- [2.1.3 Bun 1.4.4](https://github.com/murafdev/opencode-termux/releases/tag/v2.1.3-bun144.1): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.1.3-bun144.1/install.sh | sh`
- [2.1.3 Bun 1.4.0](https://github.com/murafdev/opencode-termux/releases/tag/v2.1.3): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.1.3/install.sh | sh`

## Provenance

Candidate run `46522845511`, commit `29417899eb093a053608f725f0c95697a9d72371`. Artifact: `216,277,368` bytes, SHA-256 `efb13e9bd51e49d9c12eafeaf6553847bfe3697c09dba37ed24179fc8f423c42`. CI verified the 750-module graph, the embedded OpenTUI 0.9.9 `libopentui.so` (4,884,480 bytes, SHA-256 `9aee3e2d8c9c879423ab39128f210d106c7cc57c867224e0e27864cdafe29f69`, 293 `ot_*` symbols), and the Bionic linkage guards. The Linux unit suite passed.

On device, the exact artifact passed SHA-256, `--version` reported `opencode v2.4.3`, the TUI started, and `/q` exited cleanly. Single-device validation; report device-specific problems.
