# Security policy

## Reporting a vulnerability

Report security problems privately through
[GitHub security advisories](https://github.com/murafdev/opencode-termux/security/advisories/new).
Do not open a public issue for them.

This repository covers the Termux build: the installer, the release workflows,
the Android/Bionic transplant, and the patches applied during the build.
Problems in OpenCode itself belong upstream at
[anomalyco/opencode](https://github.com/anomalyco/opencode/security).

## Supported versions

Only the latest release receives fixes. Older releases stay available for
rollback but are not patched.

## What the build already does

- Release assets are built in GitHub Actions from pinned inputs and signed with
  keyless Sigstore; `install.sh` verifies them when `cosign` is installed.
- Dependencies are scanned with OSV. Accepted residual risk and every
  suppression are documented in [`security/`](security/).
