# OpenCode 2.4.5 for Termux — Bun 1.4.4 build

OpenCode `2.4.5` on Android/aarch64 Bionic with Bun 1.4.4 and OpenTUI 0.9.13. No PRoot or glibc.

```sh
curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.5/install.sh | sh
```

`opencode --version` reports `2.4.5`. The installer keeps chats, sign-ins, and configuration. This release also covers upstream 2.4.4, which had no Termux release.

## What changed

- OpenCode updated to `2.4.5` from pinned commit `891bb1ba27226896e237752663fa4d9e5067ed1d`.
- OpenTUI updated to `0.9.13`, built with Zig `0.17.1`. The Bionic guards, file-prefix map, and TLSDESC shim were re-verified against the 0.9.13 tag; the Android build ships only `libopentui.so`.
- The binary was built in GitHub Actions as a 725-module source graph and transplanted onto the hash-verified Android Bun 1.4.4 runtime.
- Security: `ws` is forced to 8.23.1 to fix GHSA-37g9-w4hg-h9qr (memory exhaustion through automatic pong replies), which upstream 2.4.5 still ships. The build re-resolves the lockfile and requires a pinned SHA-256, so the dependency graph stays locked, and the OSV gate scans that same lockfile.
- OSV: 446 packages; suppressions for `zod@3.25.76`, `cross-spawn@7.0.6` (Windows-only advisories), and `tar@7.5.22` with a short 2027-01-15 expiry. pacote already drops symlink and hardlink entries before tar unpacks them, so the tar extraction escapes are blocked; a malicious npm package can still crash or exhaust memory during its own install. The fix needs tar 8, which pacote does not support yet. Five below-threshold `glob`/`minimatch`/`tar` findings are tracked. Details: `security/deferred-hardening.md`.
- The native `opencode upgrade` guard points at this release; `opencode uninstall` keeps user data.

## Notable upstream changes

- MCP servers survive dropped connections: tools stay listed, the next call reconnects, and new sessions start from each server's saved tool list. Several MCP reconnect and sign-in fixes.
- TUI: Markdown math in replies, Mermaid diagrams fit their width, `-p` short for `--prompt`, session navigation by ID in the Command Palette, and keybindings reload live on config changes.
- With no default model configured, `opencode run` and API clients use the model of your most recent session.
- Plugins using the `session.http.request` hook can answer model requests directly by setting `event.response`.
- Declining a permission ends the turn cleanly, and queued prompts survive a resumed turn.
- `@file#7` now attaches only line 7; use `@file#7-` for line 7 to the end of the file.

Release assets are signed with cosign keyless signing; `install.sh` verifies the signature when `cosign` is installed and `OPENCODE_REQUIRE_SIGNATURE=1` makes it mandatory.

## Rollback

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

Candidate run `47460937342`, commit `0936a941a7f5c114968b59441f266463b85c98ca`. Artifact: `211,165,560` bytes, SHA-256 `1a63b875dc71aa0beb0e5280e582badb26487b0b25c856935b9862b5f889dd98`. CI verified the 725-module graph, the re-resolved lockfile against its pinned SHA-256, the embedded OpenTUI 0.9.13 `libopentui.so` (4,624,840 bytes, SHA-256 `11b1b20f159b9598d7f2711522dca2eb4eec596fa83d358e8f2a221758fd5331`, 293 `ot_*` symbols), and the Bionic linkage guards. The Linux unit suite and the OSV gate passed.

On device, the exact artifact passed SHA-256, `--version` reported `2.4.5`, the TUI started, and it exited cleanly. Single-device validation; report device-specific problems.
