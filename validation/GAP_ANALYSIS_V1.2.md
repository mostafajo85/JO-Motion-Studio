# Gap analysis · Release 1.2.0 against the clean-machine requirement

Reference environment: a clean Windows, macOS or Linux machine with Hermes installed and nothing else from JO Motion Studio. Method:
- a scan of all four 1.2.0 components for drive letters, usernames, profile names, cached tools/models and pre-downloaded archives;
- a review of every instruction that presumes prior state.

| # | Component · location | Assumption in 1.2.0 | Effect on a clean machine | Fix in 1.3.0 |
|---|---|---|---|---|
| G1 | Setup V1.2 §2 "Trusted inputs (from the unified package …)" | The user already has `JO-Motion-Studio-Complete-v1.2.0.zip` | Nothing to install from; executors searched drives (e.g. E:) and Downloads for it | Embedded release manifest + S1 acquisition (configured source, or a manual path given by the user); explicit ban on disk searching and guessed URLs |
| G2 | Setup V1.2 S0 "whether the package ZIPs are present" | Archives exist locally | Encouraged searching drives | S0 is environment-only; acquisition moved to S1 |
| G3 | Setup V1.2 S2 Windows notes only | Windows is the platform (EPERM, `.ps1`, `.cmd`, `\` paths) | No procedure for macOS/Linux; WSL not considered | S0 detects OS/arch/WSL/shell; S3/S7 have Windows, macOS and Linux routes; native path syntax per OS |
| G4 | Setup V1.2 S2 "Install missing Node and FFmpeg only from official sources" | The executor knows how | Free models improvise installers | Concrete methods per OS (winget IDs, Homebrew, distro + official Node tarball) with admin/sudo gating |
| G5 | Setup V1.2 S1 "full studio" default without hardware rules | The hardware can run Medium Whisper and 3D | Heavy downloads on weak machines | Whisper size by RAM, disk threshold, WebGL2 gate for the 3D logo |
| G6 | Kit 1.1.1 `music.mjs`, `fingerprint.mjs` | A `python` command exists | Fails on macOS/Linux, which ship `python3` | `pythonCommand()`: `JO_AUDIO_PYTHON` → `python3`/`python` (OS-ordered) |
| G7 | Kit 1.1.1 `narrate.mjs`, `fingerprint.mjs` | The Whisper default is `~/.cache/hyperframes/whisper` (exists only if HyperFrames transcription ran before) | A developer-like cache could mask missing configuration | Fallback kept (harmless when absent), but `fingerprint`/`env-check` report whether Whisper came from `JO_WHISPER` or from the cache fallback; Setup sets `JO_WHISPER` explicitly |
| G8 | Kit 1.1.1 / Skill 1.0.1 session check | `node -e` env listing + manual commands | No single portable proof | `env-check.mjs` (read-only, cross-platform JSON) used by Setup S5/S9/S10, the skill and Production preflight |
| G9 | Setup V1.2 hashes | The setup prompt and the packages travel together | Circular if the prompt is inside the archive it verifies | The prompt sits outside the payload and embeds the payload hash; the payload holds the inner hashes |
| G10 | START_HERE V1.2 | The user downloads the complete ZIP first | Contradicts one-file onboarding | The user downloads only the Setup prompt; START_HERE moves into the payload and applies after setup |
| G11 | Production V1.2 preflight | The setup environment equals the current machine | A stale or foreign context is not detected | `env-check` preflight; context platform compared with the live machine; audio features offered only when their checks pass |
| G12 | Kit evidence / references | Developer machine data | Already labeled `EXAMPLE_*` and redacted in 1.2.0 | Kept; the Setup and Production prompts forbid using them |

Scan results for hardcoded machine data in the 1.3.0 packages:
- `E:\`, `C:\Users\<name>`, `JO-Work`, developer CPU/GPU strings: **none** (automated audit).
- Profile names: only the proposed default `jo-motion-studio`, created new and never assumed to exist.
- Font directories: none outside the kit's bundled `assets/fonts`.
