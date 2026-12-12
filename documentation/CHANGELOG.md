# Changelog · JO Motion Studio

## 1.3.0 — Universal clean-machine installation

**Architecture**
- **One-file onboarding.** The user starts with `01_Setup_Master_Prompt_V1.3.md` only. It embeds a versioned release manifest (payload name and SHA-256, inner package versions and hashes, platforms, requirements, configured source).
- **Payload archive** `JO-Motion-Studio-Payload-v1.3.0.zip`. The Setup prompt sits outside it, so there is no circular checksum.
- **Acquisition stage (S1).**
  - Maintainer-configured direct, GitHub Releases or Google Drive source, with a manual fallback.
  - Hash verified before extraction; safe archive listing; inner `SHA256SUMS.txt` check.
  - No guessed URLs and no disk searching.
  - `maintainer/configure_release.py` sets the source without touching checksums. As shipped the source is **unconfigured** (manual route).
- **S0–S10 workflow** with an objective, inputs, actions, verification, recovery and gate for every stage; resumable through `SETUP_STATE.json`.
- **Platform-specific procedures.**
  - Windows: winget or official installers.
  - macOS: Homebrew or official installers.
  - Linux: distro packages plus official Node binaries.
  - WSL is detected.
  - Hardware-aware choices: Whisper size by RAM, CPU paths, the WebGL2 gate for the 3D logo, disk checks.
  - Least-privilege defaults.
- **Test levels** CLEAN / ISOLATED / EXISTING / STATIC / NONE, used across all documents.

**Starter Kit 1.1.1 → 1.1.2**: `env-check.mjs` (cross-platform, read-only); portable Python resolution (`python3` on macOS/Linux); Whisper source reporting (`JO_WHISPER` vs the HyperFrames cache fallback). Recipes, schemas, assembler and QA unchanged.

**Skill 1.0.1 → 1.0.2**: targets Kit 1.1.2; the session check uses `env-check.mjs`; native path syntax per OS; platform test levels stated.

**Production Master Prompt V1.2 → V1.3**: preflight via `env-check.mjs`; portability rule (only this machine's context, nothing from the developer's machine); stale-context detection by platform; audio features offered only when their checks pass.

**Removed assumptions (see `validation/GAP_ANALYSIS_V1.2.md`)**: a pre-downloaded complete ZIP; Windows-only setup; a `python` command; the HyperFrames Whisper cache counting as configuration; `\`-style paths in generic instructions.

## 1.2.0

### Starter Kit 1.1.0 → 1.1.1
Full details are in the kit's `CHANGELOG_V1.1.1.md`.
- **Sync semantics.**
  - Word/segment/manual cue binding, with a narration identity check.
  - Music analysis sidecars bound to the audio bytes, and beat `index` events.
  - Onset/emphasis/settle phases from each recipe's actual timeline, plus `suggestedCueFrame`.
  - `syncToleranceMs` (default 200). `planned-audio` fails beyond it, is `limited` for weak bindings, and is never called observed sync.
- **Explicit content.** No content defaults. `content-explicit` check, `illustrative` flag. Examples fixed, and demo numbers labeled as demo.
- **Format qualification.** Unsupported formats are rejected; untested pairs are `limited`.
- **QA trust anchor.** QA regenerates the HTML from the locked recipes, checks media content addresses and checks fonts against the lock. The 3D mesh pixel hero check and per-scene content-label hero check are added. `recipeAssembly` is verified only by a full self-test on the host.
- **Entrance variants** `rise|slide|scale|mask` (four recipes).
- **Hybrid clip scenes** for registry/custom work.
- **Housekeeping.**
  - `--static` self-test and 21 new regression fixtures.
  - OS temp folder used instead of the kit folder.
  - Better path redaction, and developer paths removed from the historical evidence.
  - Developer context renamed to `reference/EXAMPLE_*`.
  - Kit `LICENSE`/`NOTICE` added.

### Skill 1.0.0 → 1.0.1
- `required_environment_variables` for `JO_KIT_ROOT`, `JO_HF_CLI`, `JO_SKILLS` and the optional Whisper/Librosa paths (documented Hermes mechanism).
- Richer description for discovery. New `references/configuration.md` with a read-only session check.
- References rewritten for Kit 1.1.1: commands, content rule, sync contract, format table, hybrid clips and QA reading.

### Setup Master Prompt V1.1 → V1.2
- New trusted hashes (kit 1.1.1, skill 1.0.1, lock).
- Configuration persistence is mandatory and proven in a **new** Hermes session.
- Skill protection via `hermes curator lock` / `skills.write_approval` when present (with approval), otherwise `limited`.
- Profile creation via the documented `hermes profile create <name> --no-skills` (checked with `--help`).
- CLI installed outside the kit (`npm install --prefix`).
- Official Whisper sources (ggml-org releases, ggerganov Hugging Face models).
- The full self-test is required for `recipeAssembly: verified`. Developer example contexts are forbidden.
- Acceptance adds observed-sync measurement and an optional hybrid check.

### Production Master Prompt V1.1 → V1.2
- Five roles stated (creative, art, motion, technical, quality).
- Direction note: concept, color roles, typography hierarchy, imagery, motion vocabulary, energy curve, reading time.
- Real capability table (recipes, content variables, tested formats, entrance variants).
- Hybrid clip workflow for registry/custom scenes. The custom scene is authored in full by the director, or not delegated at all.
- Corrected speech-timing contract (word binding, `align`, `suggestedCueFrame`, planned vs observed).
- TTS scripts use only tags documented for the chosen model.
- QA reading guide; bounded discovery request templates; `/jo-motion-studio` instruction header with a fallback.
