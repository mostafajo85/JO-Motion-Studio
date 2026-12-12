# Platform compatibility · JO Motion Studio 1.3.0

Test levels used everywhere in this release:

| Code | Meaning |
|---|---|
| **CLEAN** | Installed and run on a clean machine (Hermes only) by following Setup V1.3 |
| **ISOLATED** | Run in a new, isolated Hermes profile on a machine that already had tools installed |
| **EXISTING** | Run on the maintainer's existing installation |
| **STATIC** | Source-level tests without HyperFrames/Chromium (no render) |
| **NONE** | Not tested |

## Matrix

| Platform | Install procedure in Setup V1.3 | Kit render | Whisper | Librosa | Test level |
|---|---|---|---|---|---|
| Windows 10/11 x64 | documented (winget or official installers) | Kit 1.1.0 rendered | Medium CPU on real Arabic with Kit 1.1.0 | 0.11.0 with Kit 1.1.0 | **EXISTING** (1.1.0); 1.1.2 **NONE** at runtime; **CLEAN NONE** |
| Windows on ARM | not specifically documented | — | — | — | **NONE** |
| macOS Apple Silicon / Intel | documented (Homebrew or official installers) | — | — | — | **NONE** |
| Linux x64 (Debian/Ubuntu family) | documented (distro packages + official Node binaries) | — | — | — | **STATIC** (kit 1.1.2 static self-test, env-check, mix, assembly in a sandbox) |
| Other Linux distributions | generic guidance only | — | — | — | **NONE** |
| WSL 2 | treated as Linux inside WSL | — | — | — | **NONE** |

Vendor statements, not our tests:
- whisper.cpp lists macOS (Intel and Arm), Linux and Windows (MSVC and MinGW) among its supported platforms.
- HyperFrames needs Node and a Chromium it manages through `browser ensure`. Its `doctor --json` is the authority for each machine.

## Hardware guidance (heuristics, not measured limits)

| Resource | Guidance |
|---|---|
| RAM < 8 GB | Whisper Small or no Whisper; avoid long batch renders; prefer non-3D recipes |
| RAM ≥ 8 GB | Whisper Medium allowed |
| Free disk | ≥ 5 GB recommended (runtime + browser + models + renders); Medium model alone ≈ 1.53 GB |
| GPU | Not required. Kit transcription runs on CPU (`--no-gpu`); GPU parity is not qualified |
| WebGL2 | Needed only for `logo-3d-reveal`; if doctor/render shows no WebGL2, mark the logo recipe unavailable |
| Network | Needed for setup downloads and during every render (GSAP/Three.js CDN) |

## Administrative privileges

The default plan avoids admin rights where a documented user-level route exists:
- Node and the HyperFrames CLI go in a user folder.
- Python venvs and Whisper models go in a user folder.

System package managers (`winget` machine scope, `apt`, Homebrew's first install) may ask for admin or sudo. The Setup Director asks first and explains why.
