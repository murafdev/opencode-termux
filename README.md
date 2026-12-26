# OpenCode 2 native for Termux

[OpenCode](https://opencode.ai) is an AI-powered terminal coding assistant. This project ships it as a native Android/aarch64 Bionic binary for [Termux](https://termux.dev): no PRoot, no glibc.

This is the `murafdev` fork of [Spectra010s/opencode-termux](https://github.com/Spectra010s/opencode-termux). The latest Termux build runs OpenCode **2.6.7** on Android/Bionic Bun **1.4.4** with OpenTUI 0.9.18, including the Android 11+ heap-pointer-tagging fix and Google Play Termux startup support. Older builds stay available for [rollback](#roll-back-to-an-older-release).

## Why this fork

- **Native single binary.** OpenCode 2 on Android/aarch64 Bionic. No PRoot, glibc, Node.js, or npm.
- **Verifiable releases.** Built in GitHub Actions from pinned inputs and checked against a hash-pinned lock file. Checksums and the release archive are signed with keyless Sigstore; install `cosign` and set `OPENCODE_REQUIRE_SIGNATURE=1` to enforce verification.
- **Vulnerability gate.** Dependencies are scanned with OSV in CI.
- **Android 11+ and Google Play Termux fixes** for TUI startup.

## How this was made

Developed with AI coding agents. I read the installer and release workflow, and I test each release on a real device (Xiaomi Poco X6 Pro, Android 16) as part of release validation and record the result in the release notes. Other Android versions are untested by me; the build targets Android 9+. Please [open an issue](https://github.com/murafdev/opencode-termux/issues) with your device model, Android version, and Termux version (GitHub/F-Droid or Google Play) if something breaks. Report security problems privately through [GitHub security advisories](https://github.com/murafdev/opencode-termux/security/advisories/new).

## Requirements

- Termux on an Android/aarch64 device running Android 9 (API 28) or newer.
- About 500 MiB free during installation for download, extraction, and atomic replacement; the installed Bun 1.4.4 binary is about 177 MiB. The exact archive size and checksums are listed on the release page.
- `curl` and `sha256sum` in Termux. `cosign` is optional and enables Sigstore signature verification. No Node.js, npm, root, or PRoot is needed to run it.

## Install

In Termux:

```sh
curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.6.7/install.sh | sh
```

The installer downloads the [GitHub release](https://github.com/murafdev/opencode-termux/releases) archive, checks both the archive and the extracted binary against the release checksum file, and installs the binary as `~/.local/bin/opencode`. It does not silently edit your shell startup files.

When `cosign` is on `PATH`, the installer also verifies the keyless Sigstore bundles attached to `SHA256SUMS` and the archive. Verification is pinned to the `publish-native-android.yml` workflow certificate identity, the `murafdev/opencode-termux` repository, and GitHub's OIDC issuer, so a signature from another workflow or repository is rejected. Without `cosign` the installer prints a warning and continues; set `OPENCODE_REQUIRE_SIGNATURE=1` to make a missing or invalid signature fatal.

### Add `opencode` to PATH

If `~/.local/bin` is not already on your `PATH`, add it once. Termux uses Bash by default, so append it to `~/.bashrc`:

```sh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

For other shells: use `~/.zshrc` for Zsh, or run `fish_add_path ~/.local/bin` for Fish.

Verify the installation:

```sh
command -v opencode
opencode --version
```

Expected version: `2.6.7`.

### Roll back to an older release

Each older release keeps its own installer. Run the one for the version you want; it replaces only `~/.local/bin/opencode`.

<details>
<summary>Older releases (2.6.0 to 2.1.3)</summary>

| Version | Release | Install |
|---|---|---|
| 2.6.0 | [v2.6.0](https://github.com/murafdev/opencode-termux/releases/tag/v2.6.0) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.6.0/install.sh \| sh` |
| 2.5.1 | [v2.5.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.5.1) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.5.1/install.sh \| sh` |
| 2.4.6 | [v2.4.6](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.6) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.6/install.sh \| sh` |
| 2.4.5 | [v2.4.5](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.5) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.5/install.sh \| sh` |
| 2.4.3 | [v2.4.3](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.3) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.3/install.sh \| sh` |
| 2.4.2 | [v2.4.2](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.2) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.2/install.sh \| sh` |
| 2.4.1 | [v2.4.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.4.1) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.4.1/install.sh \| sh` |
| 2.3.2 | [v2.3.2](https://github.com/murafdev/opencode-termux/releases/tag/v2.3.2) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.3.2/install.sh \| sh` |
| 2.3.0 | [v2.3.0-bun144.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.3.0-bun144.1) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.3.0-bun144.1/install.sh \| sh` |
| 2.2.7 | [v2.2.7-bun144.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.2.7-bun144.1) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.2.7-bun144.1/install.sh \| sh` |
| 2.2.5 | [v2.2.5-bun144.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.2.5-bun144.1) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.2.5-bun144.1/install.sh \| sh` |
| 2.2.2 | [v2.2.2-bun144.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.2.2-bun144.1) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.2.2-bun144.1/install.sh \| sh` |
| 2.2.0 | [v2.2.0-bun144.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.2.0-bun144.1) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.2.0-bun144.1/install.sh \| sh` |
| 2.1.4 | [v2.1.4-bun144.2](https://github.com/murafdev/opencode-termux/releases/tag/v2.1.4-bun144.2) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.1.4-bun144.2/install.sh \| sh` |
| 2.1.3 (Bun 1.4.4) | [v2.1.3-bun144.1](https://github.com/murafdev/opencode-termux/releases/tag/v2.1.3-bun144.1) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.1.3-bun144.1/install.sh \| sh` |
| 2.1.3 (Bun 1.4.0) | [v2.1.3](https://github.com/murafdev/opencode-termux/releases/tag/v2.1.3) | `curl -fsSL https://github.com/murafdev/opencode-termux/raw/v2.1.3/install.sh \| sh` |

</details>

The older v2.1.2 release is also retained. Back up your OpenCode data before downgrading in case a future OpenCode version migrates the session database.

### Shared storage and project files

Installing and running OpenCode needs **no Android storage permission**: the binary, configuration, and sessions live inside Termux's private home directory.

To open projects stored in shared storage (Downloads, Documents, an SD card), grant Termux access once:

```sh
termux-setup-storage
```

Approve the Android prompt. On Android 11 and newer you may also need to allow **All files access** for Termux in Android Settings → Apps → Termux → Permissions. The command creates shortcuts under `~/storage`, for example `~/storage/shared` (`/sdcard`) and `~/storage/downloads`:

```sh
cd ~/storage/shared/Documents/my-project
opencode
```

OpenCode writes its own data under `~/.local/share/opencode` and only touches the project files you open. Keeping projects under the Termux home directory (for example `~/projects`) avoids Android scoped-storage restrictions entirely.

No apt/pacman package for this build has been published by this project.

### Android 11+ pointer tagging

Android 11 and newer tag 64-bit heap pointers in the top byte. OpenTUI converts native pointers to JavaScript numbers and rejects addresses above `Number.MAX_SAFE_INTEGER`, which aborted TUI startup with `Pointer exceeds safe integer range`. This build's renderer library disables heap tagging as soon as it loads, so the context handle and later allocations reach JavaScript untagged. No wrapper script or extra library is installed.

### TUI plugin compatibility

This build embeds Bionic OpenTUI 0.9.18. OpenCode 2.6.7 requires TUI plugins to use `@opentui/core` and `@opentui/solid` 0.9.4 or later; 0.9.18 removes the unused `TextareaProps.onKeyPress` from `@opentui/solid` (use `onKeyDown`). Renderers passed to `registerCodeBlockRenderer` now receive an OpenTUI block (`block.text`) instead of a Markdown token; `codeBlockStyle` and `escaped` are gone. The earlier ScrollBox facade and `RenderContext` changes also remain, so plugins built only for OpenTUI 0.8 or older need an update before they work with this release.

### No browser Web UI

OpenCode 2.6.0 rebuilt its browser Web UI in Rust compiled to WebAssembly, which needs a separate Rust toolchain build. This Termux build leaves it out (`--skip-web-ui`, as upstream's Nix package currently does), so `opencode web` and `opencode serve` serve no browser page. The terminal TUI, the background server it starts, and the HTTP API are unaffected. Install 2.5.1 from the rollback list if you need the old Web UI.

### Google Play Termux

The Google Play build of Termux executes app-data binaries through `/system/bin/linker64` (the Android 10+ W^X workaround). This build detects that mode, resolves the real `opencode` path from `argv[0]`, and re-execs its server through `/system/bin/sh`, so the TUI and standalone mode start normally.

If you installed an earlier v2.1.2 build (before the Play Store fix) and see `error: expected absolute path: "serve"` or `Standalone server exited before reporting readiness`, install the current build with the command above. GitHub/F-Droid Termux is unaffected.

## Migrating from v1

The installer replaces only `~/.local/bin/opencode`; it does not delete your chats, sign-ins, or configuration. OpenCode v2 can migrate the existing SQLite database at `~/.local/share/opencode/opencode.db` in place. Back up your OpenCode data before switching if you might need to return to v1. The command remains `opencode`, not `opencode2`.

## Uninstall

`opencode uninstall` stops its background services, removes its cache and this project's installed binary, but keeps chats, sign-ins, and configuration. Preview it first:

```sh
opencode uninstall --dry-run
opencode uninstall
```

If the command cannot start, remove only the installed binary manually:

```sh
rm -f ~/.local/bin/opencode
```

## Build from source

The current build is produced from pinned source in GitHub Actions, not uploaded from a maintainer's phone. Follow the [native build guide](docs/native-v2-build.md) to reproduce it or use the separate on-device build path for supported versions; the [transplant guide](docs/transplant.md) explains the Bionic runtime and native renderer.

## Releases and provenance

The latest release is [v2.6.7](https://github.com/murafdev/opencode-termux/releases/tag/v2.6.7): OpenCode 2.6.7 on Android/Bionic Bun 1.4.4 with the Bionic OpenTUI 0.9.18 renderer, without the browser Web UI. The exact CI artifact passed checksum and `--version` verification, interactive TUI startup, and a clean exit on one Android device; broader device coverage is still welcome. Older releases are listed under [Roll back to an older release](#roll-back-to-an-older-release) and on the [releases page](https://github.com/murafdev/opencode-termux/releases).

The [build workflow](.github/workflows/build-native-android.yml) builds the Bun 1.4.4 source graph. The [release workflow](.github/workflows/publish-native-android.yml) downloads the tested CI artifact, verifies its hashes and transplant report, then publishes it; the phone's local copy is never uploaded. The CI runner skipped its Android runtime probe because it is not AArch64, so the on-device checks are reported separately. [Build inputs](tools/supply-chain-lock.json) are pinned to specific versions, hashes, or commits. Releases are manual, not weekly automatic updates.

This project is derived from [Hope2333/opencode-termux](https://github.com/Hope2333/opencode-termux) via [Spectra010s/opencode-termux](https://github.com/Spectra010s/opencode-termux); OpenCode itself is [upstream](https://github.com/anomalyco/opencode). Older docs in this repository describe upstream package lines and may not apply to this release. See [LICENSE](LICENSE) for this repository; dependencies retain their own licenses.

## Maintainer

Upstream project: Adeloye Adetayo ([Spectra010s](https://spectra010s.com/?utm_source=github)).

Fork builds and releases: [@murafdev](https://github.com/murafdev).
