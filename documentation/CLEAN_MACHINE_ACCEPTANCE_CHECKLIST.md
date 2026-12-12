# Clean-machine acceptance checklist · Release 1.3.0

**Starting state:** a supported OS with Hermes Agent installed and working, internet access, and **nothing else** from JO Motion Studio: no Node, FFmpeg, HyperFrames, skills, kit, Python audio env, Whisper or fonts added for this project. Use a fresh VM or a new OS user account. Record which.

**Record the test level per item:** CLEAN / ISOLATED / EXISTING / STATIC / NONE (see `PLATFORM_COMPATIBILITY.md`). Repeat the whole list per platform. One platform passing says nothing about the others.

| # | Criterion | Evidence |
|---|---|---|
| 1 | The user gave the external assistant **only** `01_Setup_Master_Prompt_V1.3.md` | chat transcript |
| 2 | The Director identified OS, architecture, WSL, CPU, RAM, GPU and free disk from the S0 probe | `ENVIRONMENT_AUDIT.json` |
| 3 | The payload was acquired from the configured official source, or by the manual route when unconfigured or blocked. No guessed URL, no disk search | download log |
| 4 | Payload SHA-256 matched before extraction. Entries were listed and safe. `SHA256SUMS.txt` and both inner package hashes matched | hash outputs |
| 5 | Every required dependency installed or explicitly classified as unavailable, with the reason. Optional modules (Whisper, Librosa) installed or declined | install log, `env-check.json` |
| 6 | A new dedicated Hermes profile was created. No existing profile was changed | `hermes profile` output before/after |
| 7 | The official HyperFrames and GSAP skills were installed inside that profile, with unique names and actual loading | skill load output |
| 8 | Kit 1.1.2 extracted outside skill folders, `integrity verify` ok. Skill 1.0.2 installed and loading | integrity JSON, skill content |
| 9 | Configuration survived a **new** Hermes session. `env-check.mjs` there reports required checks `pass` and `JO_KIT_ROOT` matching the kit | new-session `env-check.json` |
| 10 | A test project with explicit Arabic content was assembled and rendered (strict) | storyboard, MP4, `ffprobe` |
| 11 | Arabic typography: QA `font-metadata` verified, `hero` verified, joined Arabic visually correct in the stills | QA JSON, stills, user confirmation |
| 12 | If Whisper was enabled: `narrate.mjs --words` on authorized real speech, transcript reviewed, ≥ 2 word-bound cues, `planned-audio` verified | timing JSON, QA |
| 13 | Machine QA: full `self-test` status `pass`; final `qa.mjs` with the MP4 `pass` (or explained `partial`) | `self-test.json`, `qa.json` |
| 14 | `MOTION_STUDIO_CONTEXT.json` generated on this machine (`recipeAssembly: verified`) and accepted by Production Master Prompt V1.3 in a new external chat (preflight passes) | context, chat |

Result per platform: `clean-pass`, `clean-pass-limited` (list the limited items) or `fail`. Only a `clean-pass` lets the public matrix list that platform as **CLEAN**.
