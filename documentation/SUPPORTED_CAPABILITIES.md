# Supported capabilities · JO Motion Studio 1.3.0

Components: Starter Kit 1.1.2 · Skill 1.0.2 · Setup Master Prompt V1.3 · Production Master Prompt V1.3. Test-level codes are in `PLATFORM_COMPATIBILITY.md`.

## Installation and acquisition

| Item | Status |
|---|---|
| Embedded release manifest, payload hash, inner package hashes | implemented; verified by the release audit (STATIC) |
| Automatic payload download | implemented as instructions; **source not configured** in this build → manual route; no real download tested (NONE) |
| configure_release.py (direct/github/gdrive/manual) | implemented; tested in sandbox (STATIC) |
| Platform procedures Windows/macOS/Linux | documented; no clean-machine run (NONE) |
| env-check.mjs | implemented; runs on Linux sandbox (STATIC) |
| Hermes profile creation, required_environment_variables persistence, curator lock | documented Hermes features; not run by us (NONE) |

"Verified" below means "a real run exists", with its scope. Static means run without HyperFrames/Chromium. Kit 1.1.0 evidence (Windows, real renders) is kept in `evidence-v1.1.0/`. It applies to the default `rise` path, which 1.1.1 did not change. Everything new in 1.1.1 needs the local acceptance run before it can be called verified on your machine.

| Capability | 1.1.1 status | Evidence / limits |
|---|---|---|
| Recipe assembly, schema validation, content-explicit rule, determinism | static tests pass | `self-test --static` (Linux, Node 22). Full self-test pending on Windows. |
| Six recipes, default `rise` entrance, tested formats | verified in 1.1.0 renders | See `FORMAT_AND_DURATION_GUIDE.md` table. Untested pairs → QA `limited`. |
| Entrance variants slide / scale / mask | implemented, not rendered | QA `entrance-variant: limited`. |
| Source regeneration (QA trust anchor) | static tests pass | Detects edited compositions even when project hashes are rewritten (NEGATIVE-16). |
| 3D logo hero pixel check | implemented, decoder unit-tested | Needs a real snapshot; NEGATIVE-19 is a runtime fixture. A tagline alone no longer satisfies the hero check. |
| Speech cue binding (word / segment / manual), identity check, tolerance | static tests pass | NEGATIVE-09…12, POSITIVE-02…04 use a **synthetic** timing sidecar. Real Arabic speech still needs the acceptance run. |
| Music analysis binding and beat-index events | static tests pass | NEGATIVE-14, -15, POSITIVE-05 use a **synthetic** analysis sidecar; Librosa was not run for 1.1.1. |
| Hybrid clip scenes | static tests pass; render untested | Probe/identity/assembly/batch plan tested. Playback inside the HyperFrames render not yet observed. |
| Batch planning | tested (static) | 1,920-frame example plans into 8 batches. Batch render not run for 1.1.1. |
| Audio mix (FFmpeg) | tested on Linux FFmpeg | Music-only example: final −14.01 LUFS, −3.41 dBTP. Speech ducking still needs listening. |
| Native Whisper word timing logic | unit test passes | `test-whisper-words.mjs` (synthetic). whisper.cpp was not run for 1.1.1; 1.1.0 ran Medium CPU on real Arabic. |
| Runtime checks (lint, check, contrast, layout, craft, snapshot) | not run for 1.1.1 | Require the pinned CLI + Chromium; covered by the full self-test and acceptance. |
| Observed audiovisual sync, human visual approval | never automated | Always separate gates. |
| Offline rendering | not supported | GSAP and Three.js load from jsDelivr. |
| Linux / macOS production | not qualified | Static tests ran on Linux only. |

Discovery only (not kit integrations): HyperFrames registry via pinned `catalog --query … --json`, Iconify (per-set licenses), Openverse (anonymous access may fail), OpenGameArt (per-item licenses), official `gsap-plugins` skill (optional).

## Platform test levels (Kit 1.1.2)

| Platform | Level |
|---|---|
| Windows 10/11 x64 | Kit 1.1.0 real renders on the maintainer's existing installation. Not tested on a clean machine. 1.1.1/1.1.2 not rendered. |
| macOS (Apple Silicon / Intel) | not tested |
| Linux x64 | static tests only (sandbox, no HyperFrames/Chromium) |
| WSL | not tested; it counts as Linux inside WSL |
