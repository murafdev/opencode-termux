# OpenCode 2.6.7 for Termux — Bun 1.4.4 build

OpenCode `2.6.7` on Android/aarch64 Bionic with Bun 1.4.4 and OpenTUI 0.9.18. No PRoot or glibc.

```sh
curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.6.7/install.sh | sh
```

`opencode --version` reports `2.6.7`. The installer keeps chats, sign-ins, and configuration.

> **Upgrading deletes `/secret` values.** Upstream removed the opt-in `env_secrets` experiment, and 2.6.7 clears any secrets stored with it on first start. Copy them out of 2.6.0 first if you used it.

## What changed

- OpenCode updated from 2.6.0 to `2.6.7`, from pinned commit `e78283a2217c8c7501c5b45a4687ab1781f8e8c2`. Bun 1.4.4, OpenTUI 0.9.18, Zig 0.17.1, and all third-party dependency versions are unchanged.
- The binary was built in GitHub Actions as a 787-module source graph and transplanted onto the hash-verified Android Bun 1.4.4 runtime. It is about 177 MiB.
- Still no browser Web UI: `opencode web` and `opencode serve` serve no browser page. The TUI is unaffected. Use 2.5.1 if you need the Web UI.
- Security: `ws` stays at 8.23.1. OSV: 446 packages; suppressions for `zod@3.25.76` and `tar@7.5.22`, plus new ones for `domutils@3.2.2` and `parse5@7.3.0`, whose vulnerable code this CLI never calls. 2.6.0 has the same dependencies. Details: `security/deferred-hardening.md`.
- The native `opencode upgrade` guard points at this release; `opencode uninstall` keeps user data.

## Notable upstream changes since 2.6.0

- Long tool outputs are truncated in the middle, keeping the head and tail, with a marker showing where the full output was saved.
- Shell commands run with non-interactive defaults (`TERM=dumb`, `NO_COLOR=1`, `cat` pagers, no Git prompts).
- `Persistent` mode is offered on more Responses API models. Google AI plan sessions default to Gemini Helium at `high` effort; a configured default is kept.
- TUI: `Ctrl+Shift+P` and `Super+K` also open the command palette, `Super+Alt+[` and `Super+Alt+]` step between your messages, and `--continue` opens the session while older prompts load.
- Stopping an unanswered prompt no longer waits 1 to 1.4 seconds, and `opencode run` no longer hangs on queued prompts.
- MCP sign-ins survive token refreshes, and Microsoft Entra multi-tenant servers can sign in.
- The `idle_compaction` and `wait` experiments were also removed.
- SQLite migrations are forward-only, and 2.6.7 adds two. Back up `~/.local/share/opencode` before upgrading if you may roll back to 2.6.0.

Release assets are signed with cosign keyless signing; `install.sh` verifies the signature when `cosign` is installed and `OPENCODE_REQUIRE_SIGNATURE=1` makes it mandatory.

## Rollback

- [2.6.0](https://github.com/murafdev/opencode-termux/releases/tag/v2.6.0): `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.6.0/install.sh | sh`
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

Candidate run `51866883441`, commit `0f9f9b29f9e89a0b0730fa2f91fc18ba0f52fc73`. Artifact: `185,999,736` bytes, SHA-256 `5bcc11f75d569c32c0854ccebb4951fb07dd1715264615e5529909fee2e9a85a`. CI verified the 787-module graph, the embedded OpenTUI 0.9.18 `libopentui.so` (4,658,656 bytes, SHA-256 `507551373da96b0965447675b5e0b0239004c17149646ac408ea2706c56a60b2`), and the Bionic linkage guards. The Linux unit suite passed.

On device, the exact artifact passed SHA-256 and `--version`, the TUI started, a prompt got a reply, scrolling, resizing, copy/paste, and `@` file search worked, and it exited cleanly. Single-device validation; report device-specific problems.
