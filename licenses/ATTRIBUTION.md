# Asset and source attribution

- Alexandria static font files: Alexandria Project Authors, SIL Open Font License 1.1 (`Alexandria-OFL.txt`). The 700 and 800 file names refer to the verified static weight; font bytes unmodified.
- Geist Bold outline conversion: Geist Project Authors, SIL Open Font License 1.1 (`Geist-OFL.txt`). The basic-Latin Three.js typeface JSON is retained from the local B1.2/HyperFrames registry asset; not the font used for Arabic text.
- `logo-3d-reveal`: adapted from HyperFrames registry `extruded-logo` ([upstream project](https://github.com/heygen-com/hyperframes)), Apache 2.0, and local B1.2. Changes include per-instance IDs, local verified Alexandria, single-direction-safe DOM tagline, and removal of unused font/CDN references. The original Three.js bevel, softbox and time-derived transforms are retained. See `HyperFrames-LICENSE.txt`.
- `kinetic-typography` uses the full-phrase timing concept from local Test B2 (itself inspired by `caption-kinetic-slam`); implementation, layout and choreography rewritten.
- No HyperFrames, GSAP, Three.js, Chrome, or FFmpeg binaries are redistributed. GSAP 3.15.0 and Three.js 0.184.0 are pinned runtime references; [GSAP license](https://gsap.com/standard-license/), [Three.js MIT](https://github.com/mrdoob/three.js/blob/r184/LICENSE).
- Starter Kit original code, original illustrative SVGs, synthesized demo audio (`scripts/synth-demo.py`) and synthetic test fixtures: Apache License 2.0, see the kit's own `LICENSE` and `NOTICE`. The kit includes no experimental third-party music, narrations, logos, or screenshots. Do not include your production assets in public packages unless you have the rights.

- Fixture data in `fixtures/data/` (timing and beat lists) is hand-written synthetic test data, not transcriptions or measurements.
