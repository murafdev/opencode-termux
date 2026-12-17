# OpenCode 2.6.0 for Termux — Bun 1.4.4 build

OpenCode `2.6.0` on Android/aarch64 Bionic with Bun 1.4.4 and OpenTUI 0.9.18. No PRoot or glibc.

```sh
curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.6.0/install.sh | sh
```

`opencode --version` reports `2.6.0`. The installer keeps chats, sign-ins, and configuration.

## What changed

- OpenCode updated to `2.6.0` from pinned commit `9399e28ed575268f8fedd04d790b7c32c0352b54`.
- OpenTUI updated to `0.9.18`, built with Zig `0.17.1`. The Android renderer patches apply unchanged; the build ships only `libopentui.so`.
- **No browser Web UI.** 2.6.0 rebuilt the Web UI in Rust/WebAssembly; this build leaves it out, so `opencode web` and `opencode serve` serve no browser page. The TUI is unaffected. Use 2.5.1 if you need the Web UI.
- The binary was built in GitHub Actions as a 775-module source graph and transplanted onto the hash-verified Android Bun 1.4.4 runtime. Without the Web UI it is about 177 MiB, down from 202 MiB.
- Security: `ws` stays at 8.23.1. OSV: 446 packages; suppressions for `zod@3.25.76` and `tar@7.5.22`. Details: `security/deferred-hardening.md`.
- The native `opencode upgrade` guard points at this release; `opencode uninstall` keeps user data.

## Notable upstream changes

- Subagents can delegate to their own subagents by default (nesting depth 2).
- Claude models above 432k tokens now cap at 432,000 and auto-compact near 367,200; direct OpenAI keys cap GPT-6.1+ Sol and Terra at 500,000. Opt out with `limit.context` or the plugin switches in the upstream notes.
- Code automations no longer stop at 30 seconds; set an explicit `timeout` where needed. Foreground `shell` calls move to the background after 10 minutes.
- TUI: running image and video jobs are listed under **Jobs** with `ctrl+d` to cancel; prompt-cache hit rates and subagent spend are shown live; pinned sessions beyond the first 50 survive restarts.
- OpenTUI 0.9.18 fixes Sixel images and focus reporting in Zellij and mosh. Plugin authors: `@opentui/solid` drops `TextareaProps.onKeyPress` (use `onKeyDown`).
- SQLite migrations are forward-only. Back up `~/.local/share/opencode` before rolling back to 2.5.1.

Release assets are signed with cosign keyless signing; `install.sh` verifies the signature when `cosign` is installed and `OPENCODE_REQUIRE_SIGNATURE=1` makes it mandatory.

## Rollback

- [2.5.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.5.1): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.5.1/install.sh | sh`
- [2.4.6](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.6): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.6/install.sh | sh`
- [2.4.5](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.5): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.5/install.sh | sh`
- [2.4.3](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.3): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.3/install.sh | sh`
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

Candidate run `50028983308`, commit `86eaecfb4d0ac92690b7d87fe41ce4038ab9e9e3`. Artifact: `185,803,128` bytes, SHA-256 `df096ad4c5ddd7f70f482e717ef42f5e42823ef36abfcd245a940dc8d64687e1`. CI verified the 775-module graph, the embedded OpenTUI 0.9.18 `libopentui.so` (4,658,656 bytes, SHA-256 `f8a3d24868b9bad86ff2511e1af63561ae0a8d1ed8f824d1155f1b780a2dde6e`), and the Bionic linkage guards. The Linux unit suite passed.

On device, the exact artifact passed SHA-256, `--version` reported `opencode v2.6.0`, the TUI started, scrolling, resizing, and copy/paste worked, and it exited cleanly. Single-device validation; report device-specific problems.
