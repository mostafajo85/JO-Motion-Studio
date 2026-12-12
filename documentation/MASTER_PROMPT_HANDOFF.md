# Master Prompt handoff · Kit 1.1.2

Contract between this kit, the `jo-motion-studio` Hermes skill 1.0.2, Setup Master Prompt V1.3 and Production Master Prompt V1.3.

## Setup agent

1. Unpack the kit **outside** every skill-discovery folder. Verify the archive SHA-256 before extracting. Run `node scripts/integrity.mjs verify` (`ok: true`).
2. Platform and runtime (any OS; detect first with the OS shell, then confirm with `node scripts/env-check.mjs`): Node ≥ 22.19, FFmpeg/FFprobe, HyperFrames CLI 0.10.36 installed outside the kit, Chromium via the CLI's `browser ensure`. `doctor --json` must report `.ok`.
3. Persistent configuration (read by the skill in every new session): `JO_KIT_ROOT` (required), `JO_HF_CLI` (required unless `node_modules/hyperframes` exists inside the kit), optional `JO_SKILLS`, `JO_WHISPER`, `JO_WHISPER_MODEL`, `JO_WHISPER_SIZE` (`narrate.mjs` defaults to `small` when unset), `JO_AUDIO_PYTHON`. The skill declares them as `required_environment_variables`; Hermes stores them per profile.
4. Run `node scripts/self-test.mjs <new-dir>` (full). Then generate the user's own context: `node scripts/fingerprint.mjs fingerprint.json MOTION_STUDIO_CONTEXT.json <new-dir>/self-test.json`. `capabilities.recipeAssembly` is `verified` only with a passing full self-test on this host against the current lock. Never ship or reuse `reference/EXAMPLE_*.json`.

## Production paths

- **Recipe:** `mode: "recipe"`, exact size/aspect pairs, 30 fps, integer frames. Every name in `recipe.json.contentVariables` must be written explicitly. Design-only fields never go into the storyboard. A strict schema rejects them.
- **Registry / custom:** build and check the scene in its own HyperFrames project and render an exact-length MP4. Then place it as a clip scene (`HYBRID_WORKFLOW_GUIDE.md`). The assembler and QA verify the clip's size, rate, frame count and bytes, not its design.
- **Promotion to a new recipe** is separate development: manifest, schema, layouts per format, fixtures, lock update and review.

## Timing and sync contract

- Placed time = `sourceSeconds − trimSeconds + audio.startFrame / 30`. Scene cues are scene-local frames. Captions use global seconds.
- Speech cues: `word` (verified native word) > `segment` > bare `speechSeconds` (manual). `align`: `onset | emphasis (default) | settle`. Phase formulas per recipe are in `recipe.json.cueTiming`. `jo-project.json.alignment[]` reports all phases, offset and `suggestedCueFrame`.
- Music: `timing.musicAnalysis` binds a `music.mjs` sidecar to the exact audio bytes. `events[].index` binds an exact beat or onset.
- `planned-audio`: `failed` beyond `syncToleranceMs` (default 200), `limited` with manual/segment bindings, `verified` only when all bindings are word/analysis bound and in tolerance. `observed-sync` is always a separate gate.

## Command reference

```text
node scripts/env-check.mjs [report.json]
node scripts/integrity.mjs verify
node scripts/self-test.mjs <new-dir> [--static]
node scripts/narrate.mjs <speech-audio> <new-private-dir> ar --words --srt
node scripts/check-transcription.mjs <private-dir>/NARRATION_TIMING.json <private-dir>/whisper-word-raw.json
node scripts/music.mjs <music-audio> <analysis.json> <trimSeconds> <seconds> <projectOffset>
node scripts/assembler.mjs <storyboard.json> <new-editable-dir>
node scripts/qa.mjs <editable-dir> <new-qa-dir> [final.mp4]
node scripts/batch.mjs <editable-dir> <cache-dir> --plan|--render
node scripts/mix.mjs <editable-dir> <new-mix-dir> [video.mp4]
node scripts/fingerprint.mjs <fingerprint.json> [MOTION_STUDIO_CONTEXT.json] [self-test.json]
node scripts/browser-audit.mjs <editable-dir> <local-preview-url> <report.json>
node "<pinned-hyperframes-cli.mjs>" render <editable-dir> --strict --strict-variables --fps 30 --quality looks --output <rough.mp4>
```

## Status vocabulary

Task: `pass | partial | fail | blocked`. Check/capability: `verified | limited | failed | not_tested | not_applicable` with scope `technical | visual | audio | platform`. QA `pass` needs every listed gate verified. `partial` means something is limited (untested format or variant, manual sync binding, illustrative content, clip content, untestable pixels). A QA `pass` is technical only. `human-visual` and `observed-sync` remain `not_tested` until a person reviews the output.

## Failure handling

Integrity mismatch → stop; never regenerate the lock to silence drift. Schema or content error → fix the storyboard and reassemble into a new folder. Missing model, CLI or interpreter → report a setup task; never download without approval. At most two attempts per distinct blocker.
