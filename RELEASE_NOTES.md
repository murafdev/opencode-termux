# OpenCode 2.5.1 for Termux — Bun 1.4.4 build

OpenCode `2.5.1` on Android/aarch64 Bionic with Bun 1.4.4 and OpenTUI 0.9.13. No PRoot or glibc.

```sh
curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.5.1/install.sh | sh
```

`opencode --version` reports `2.5.1`. The installer keeps chats, sign-ins, and configuration.

## What changed

- OpenCode updated to `2.5.1` from pinned commit `d98c6c183c72d0f9aa66108721b2a27c04936df2`.
- OpenTUI stays at `0.9.13`, built with Zig `0.17.1`; the Android build ships only `libopentui.so`.
- The binary was built in GitHub Actions as a 759-module source graph and transplanted onto the hash-verified Android Bun 1.4.4 runtime.
- Security: upstream now ships `cross-spawn` 7.1.2, so this build no longer overrides it; `ws` stays at 8.23.1.
- OSV: 446 packages; suppressions for `zod@3.25.76` and `tar@7.5.22`. Details: `security/deferred-hardening.md`.
- The native `opencode upgrade` guard points at this release; `opencode uninstall` keeps user data.

## Notable upstream changes

- `plugin.use` policy is stricter: it checks what npm actually installs, so a Git or URL plugin needs an allow rule for its exact source, and wildcards no longer match those sources.
- Remote MCP servers share one connection across open directories. Set `pool: false` on a server to opt out.
- Copilot Auto adds Efficiency, Balance and Intelligence tiers, and models load for `COPILOT_GITHUB_TOKEN` connections.
- Claude Agent plan limits are reported as quota errors with their reset time instead of being retried.
- TUI: reverts are cut at the reverted message, so queued prompts after it stay correct; pasted images in prompt history are saved to disk; the media viewer gains arrow-key navigation.

Release assets are signed with cosign keyless signing; `install.sh` verifies the signature when `cosign` is installed and `OPENCODE_REQUIRE_SIGNATURE=1` makes it mandatory.

## Rollback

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

Candidate run `48431812266`, commit `3e0ae5bca1bf882a577a73aee9e549b15ac7fe20`. Artifact: `211,689,848` bytes, SHA-256 `ccfe4f4e8d4e19e381666f2d3825fad9342ceb8d332bb19325c5584d8ce6d1fd`. CI verified the 759-module graph, the embedded OpenTUI 0.9.13 `libopentui.so` (4,624,840 bytes, SHA-256 `7a93c19864bf96b4dfff902424eb49c933939ec809b5f3f0dfad36dc7d6b1c5a`), and the Bionic linkage guards. The Linux unit suite passed.

On device, the exact artifact passed SHA-256, `--version` reported `opencode v2.5.1`, the TUI started, and it exited cleanly. Single-device validation; report device-specific problems.
