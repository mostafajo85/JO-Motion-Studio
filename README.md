# JO Motion Studio

An AI motion-graphics studio that runs inside **Hermes Agent**. It uses HyperFrames and GSAP to turn a brief into rendered MP4 videos in Arabic or English: titles, kinetic typography, a 3D logo reveal, captions and lower thirds. You can drive it with free LLMs.

It has four parts:

| Part | Version | What it is |
|---|---|---|
| Setup Master Prompt | V1.3 | The only file a new user downloads. It installs everything else. |
| Starter Kit | 1.1.2 | Locked recipes, deterministic assembler, QA, audio mix, narration/beat tools, self-test |
| Hermes skill `jo-motion-studio` | 1.0.2 | Runs the production workflow inside Hermes |
| Production Master Prompt | V1.3 | Optional supervisor prompt for an external chat model |

## Requirements

- Hermes Agent, installed and working
- Internet access
- About 5 GB of free disk space, or about 7 GB with the Medium Whisper model
- Windows 10/11, macOS or Linux (x64/arm64). See *Status* below.

The Setup Director installs anything missing, with your approval each time:

- Node.js 22.19 or newer
- FFmpeg
- HyperFrames CLI 0.10.36 and its browser
- Optional: whisper.cpp and Python 3.11 with librosa

## Start

1. Download `01_Setup_Master_Prompt_V1.3.md` from the [latest release](https://github.com/mostafajo85/JO-Motion-Studio/releases/tag/v1.3.0).
2. Open a new chat with any capable model (DeepSeek, Claude, ChatGPT, Gemini …), attach the file, and say **start**.
3. The model writes one instruction at a time. You paste each one into Hermes and paste back the output. The stages are:
   - **S0** — read-only machine check
   - **S1** — download and verify the release
   - **S2** — a new Hermes profile
   - **S3–S7** — runtimes, skills, Starter Kit, audio
   - **S8** — persistent settings
   - **S9** — full self-test
   - **S10** — a fresh Hermes session and a short test render that you review

Progress is saved in `SETUP_STATE.json`, so setup can resume where it stopped.

## How the payload is downloaded and verified

The Setup prompt contains the release manifest. It names:

- the official source: `mostafajo85/JO-Motion-Studio`, tag `v1.3.0`;
- the payload URL;
- the SHA-256 of the payload and of each package inside it.

In stage S1, Hermes does the following, in order:

1. Downloads `JO-Motion-Studio-Payload-v1.3.0.zip` from the release (`curl -L --fail`, or `Invoke-WebRequest` on Windows).
2. Checks its SHA-256 (`Get-FileHash`, `shasum -a 256` or `sha256sum`) against the manifest **before** extracting.
3. Lists the archive and rejects absolute paths, `..` and unexpected top folders.
4. Extracts it, then verifies `SHA256SUMS.txt` and the inner package hashes.

If the download fails, the Setup falls back to asking you for a manually downloaded copy. It never guesses another URL.

## After setup

Open Hermes in the new profile (default name `jo-motion-studio`) and run `/jo-motion-studio`, or ask Hermes to use that skill. For supervised work, give an external chat these three files:

- `02_Production_Master_Prompt_V1.3.md` (inside the payload)
- `MOTION_STUDIO_CONTEXT.json`
- `SETUP_VERIFICATION.md`

## Status: what is verified and what is not

**Verified in a Linux sandbox** (static level; evidence in `validation/`):
- the cross-component audit, 33/33;
- payload download and hash verification from a local server;
- safe extraction and inner hashes;
- kit integrity;
- the kit static self-test, 27/27 evaluated;
- 18 examples assembling;
- audio mix;
- the platform check tool;
- the maintainer configuration tool.

**Not yet tested** (awaiting clean-device acceptance):
- Windows, macOS and Linux on real machines;
- Hermes profile creation and skill installation;
- whether the settings persist into a new session;
- HyperFrames install, full self-test and strict render;
- whisper.cpp and librosa;
- the 14-point clean-machine checklist.

No platform is claimed as supported until it passes `documentation/CLEAN_MACHINE_ACCEPTANCE_CHECKLIST.md`. The remaining tests are listed in `validation/REMAINING_TESTS.md`.

**Known limits:**
- Whisper runs on the CPU only.
- The 3D logo needs WebGL2.
- Distro Node packages on Linux may be too old, so the official Node tarball is preferred.

## Repository layout

| Path | Contents |
|---|---|
| `setup/` | The configured Setup Master Prompt and `RELEASE_MANIFEST.json` (same files as the release assets) |
| `documentation/` | Installation guide (Arabic), platform matrix, package acquisition, acceptance checklist, changelog, production guide |
| `validation/` | Gap analysis, audit, test evidence and remaining tests |
| `maintainer/configure_release.py` | Sets the official download source in the Setup prompt |
| `SHA256SUMS.txt` | Checksums of the release assets |

The packages themselves (kit, skill, Production prompt) are distributed in the release assets, not in the git tree.

## License

Apache License 2.0 — see `LICENSE` and `NOTICE`. The third-party fonts and adapted assets are listed in `licenses/ATTRIBUTION.md`.
