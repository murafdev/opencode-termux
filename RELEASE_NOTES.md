# OpenCode 2.4.6 for Termux — Bun 1.4.4 build

OpenCode `2.4.6` on Android/aarch64 Bionic with Bun 1.4.4 and OpenTUI 0.9.13. No PRoot or glibc.

```sh
curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.6/install.sh | sh
```

`opencode --version` reports `2.4.6`. The installer keeps chats, sign-ins, and configuration.

## What changed

- OpenCode updated to `2.4.6` from pinned commit `9f37636147b5426080bb14cac524cca7ca71f116`.
- OpenTUI stays at `0.9.13`, built with Zig `0.17.1`; the Android build ships only `libopentui.so`.
- The binary was built in GitHub Actions as a 742-module source graph and transplanted onto the hash-verified Android Bun 1.4.4 runtime.
- Security: `cross-spawn` is updated to 7.1.2 to fix GHSA-w3gc-668g-rf8f and two older advisories; `ws` stays at 8.23.1.
- OSV: 446 packages; suppressions for `zod@3.25.76` and `tar@7.5.22`. Details: `security/deferred-hardening.md`.
- The native `opencode upgrade` guard points at this release; `opencode uninstall` keeps user data.

## Notable upstream changes

- Sessions recover automatically when a provider rejects too many attachments or an oversized request. Password-protected PDFs are replaced with an error notice before sending.
- The `read` tool reads audio and video files on Gemini native APIs.
- TUI: `/usage` shows OpenCode Go allowance windows, slash-command autocomplete lists each command once, the `prompt.hints` setting hides shortcut hints, and resizing stays fast when scrolled up.
- Prompt history and stash files are written atomically.
- The experimental `model_speeds` flag and the `/speed` and `/fast` commands were removed.

Release assets are signed with cosign keyless signing; `install.sh` verifies the signature when `cosign` is installed and `OPENCODE_REQUIRE_SIGNATURE=1` makes it mandatory.

## Rollback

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

Candidate run `48042397279`, commit `6c14c5c50d69c0b184828b03a31d5b68953a82ff`. Artifact: `211,362,168` bytes, SHA-256 `7d9f100d76958a311458022612e5f0114a86936c3706d09263209b3afa1e9973`. CI verified the 742-module graph, the embedded OpenTUI 0.9.13 `libopentui.so` (4,624,840 bytes, SHA-256 `f805d4ed8d03a9f59216beab54ece5f9736d50f2dc442d42ee8cce36c03bd65f`, 293 `ot_*` symbols), and the Bionic linkage guards. The Linux unit suite passed.

On device, the exact artifact passed SHA-256, `--version` reported `opencode v2.4.6`, the TUI started, and it exited cleanly. Single-device validation; report device-specific problems.
