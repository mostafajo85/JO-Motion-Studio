# Remaining tests before any platform can be called supported

Each test must be run by a person, on real hardware, with the evidence saved. The test level is recorded honestly: CLEAN only when the machine had nothing from this project before the run.

| # | Test | Platform | Needed evidence |
|---|---|---|---|
| R1 | Full S0→S10 on a fresh Windows 11 x64 user account with Hermes only | Windows | `SETUP_STATE.json`, `env-check.json`, full `self-test.json`, `fingerprint.json`, accepted MP4 |
| R2 | Same on macOS (Apple Silicon) | macOS | same |
| R3 | Same on Ubuntu LTS x64 (+ one WSL2 run) | Linux/WSL | same + Chromium library list from `doctor` |
| R4 | Real hosted source: configure with `configure_release.py`, download via the configured URL, hash, extract | all | the configured manifest + the hash output |
| R5 | Google Drive large-file download without sign-in (the confirmation page may block `curl`) | all | outcome; if blocked, the manual route used |
| R6 | Hermes `profile create --no-skills`, skill load in the new profile, persistence of `JO_*` across a new session | all | `hermes profile list` before/after, `env-check` in the fresh session |
| R7 | `curator lock` / `skills.write_approval` behaviour | all | shown state |
| R8 | whisper.cpp CPU build + multilingual Small/Medium on authorized speech; word review; ≥ 2 word-bound cues | each OS used | `narrate` output, QA `planned-audio` |
| R9 | librosa 3.11 venv + `probe-python.py` + `music.mjs` | each OS used | probe JSON, beats JSON |
| R10 | Strict Arabic render in the user's publish format; visual check of joined Arabic | each OS used | stills + QA |
| R11 | Paths with spaces and Arabic characters in `JO_HOME` | Windows + one other | env-check + render |
| R12 | Low-RAM machine (< 8 GB): Small model chosen, 3D logo gate respected | any | S0 audit + decisions |
