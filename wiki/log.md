# Wiki Operation Log

## [2026-11-22] init | Wiki created
- Created Heavy-tier wiki structure (`raw/`, `wiki/`, `output/`, `infranodus/`, `todos/`).
- Configured schema in `CLAUDE.md` and `AGENTS.md` (autonomous batch ingest, auto-file valuable Q&A answers, lint reminder every 10 ingests).
- Added starter templates in `wiki/_templates/` and initialized `infranodus/manifest.json`.

## [2026-11-22] ingest | Project dev history (100 commits, v0.1.0→v0.2.0) & SKILL.md physics baseline (2 sources)
- Acquired `raw/notes/project-dev-history-2026-10-to-2026-11.md` and `raw/notes/skill-md-physics-baseline-v1-72.md`.
- Created source summaries (`wiki/sources/project-dev-history.md`, `wiki/sources/skill-md-physics-baseline.md`).
- Created timeline/patch pages (`wiki/patches/project-release-timeline.md`, `wiki/patches/gt7-physics-eras.md`).
- Created codebase architecture pages (`wiki/code/architecture-overview.md`, `physics-solver-core.md`, `database-and-catalog.md`, `desktop-gui.md`).
- Created core concept pages (`wiki/concepts/gt7-80-20-modeling-stance.md`, `trail-braking-and-brake-bias.md`, `controller-vs-wheel-171.md`, `kangarooing-and-surface-grip.md`).
- Updated `wiki/index.md` and `wiki/overview.md` (total ingested sources: 2/10 toward next lint reminder).

## [2026-12-11] ingest | GT7 Update 1.73 (Spec IV Part 2) & Autumn Ring
- Ingested Spec IV Part 2 (`v1.73`) and Autumn Ring deep research reports.
- Created `wiki/circuits/autumn-ring.md` covering all 5 layouts (10 configurations with Reverse), the 25 m Classic vs 66 m+ East/West/GP elevation split, and the two-regime suspension tuning guide.
- Updated `wiki/patches/gt7-physics-eras.md` with `v1.73 (Spec IV Part 2 — Dec 10, 2026)`, noting content additions and targeted physics tweaks with no global change to `v1.71`/`v1.72` solver math.
- Registered `[[autumn-ring]]` in `wiki/index.md`.
