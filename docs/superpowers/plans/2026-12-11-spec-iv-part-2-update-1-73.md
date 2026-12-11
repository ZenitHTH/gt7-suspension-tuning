# GT7 Spec IV Part 2 (Update 1.73) Integration Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Integrate Gran Turismo 7 Update 1.73 (Spec IV Part 2) content—10 Autumn Ring layouts, 7 new vehicles, 10 new engine swaps, and updated wiki pages—into `gt7-suspension-tuning` with full test verification.

**Architecture:** Append normalized JSON records to the existing master datasets (`data/tracks_master.json`, `data/cars_master.json`, `data/engine_swaps_master.json`) so `db/catalog.py`, `db/interface.py`, CLI, and PyQt6 GUI pick them up automatically with zero code changes to the solver (`lib/` remains unchanged because Update 1.73 has no global physics overhaul). Document the patch era and Autumn Ring circuit profile in `wiki/`.

**Tech Stack:** Python 3, `pytest`, JSON datasets (`data/`), `db/catalog.py`, Obsidian-compatible Markdown (`wiki/`).

**Spec:**
- `/Users/zenithth/.gemini/antigravity/brain/95f39f52-74b5-4255-8f03-13a0911c5a10/spec-iv-part-2-update-1-73-report.md`
- `/Users/zenithth/.gemini/antigravity/brain/95f39f52-74b5-4255-8f03-13a0911c5a10/autumn-ring-gt7-deep-research.md`

## Global Constraints

- **No solver physics changes:** Core `v1.71`/`v1.72` suspension, tire, damper, and LLTD math in `lib/` and `setup.py` remain untouched.
- **Branch discipline:** Commit exclusively to `dev`; never push to `main`.
- **Dataset schema fidelity:** Every new entry in `data/*.json` must match existing field names and types so `db/catalog.py` (`_to_car_entry`, `_to_track_entry`) never returns `None`.
- **Wiki conventions (`AGENTS.md`):** `kebab-case.md` filenames, ISO 8601 dates (`2026-12-11`), Obsidian `[[wikilinks]]`, YAML frontmatter with `patch_era: v1.73-spec-iv-p2`.

## Review Focus

1. **Country/Continent mapping for new brands:** `YANGWANG` (`China` -> `Asia-Pacific`) and `HRC` (`Japan` -> `Asia-Pacific`) must resolve cleanly in `db/catalog.py` without returning `None`.
2. **Duplicate IDs in JSON masters:** New `id` strings in `data/tracks_master.json` and `data/cars_master.json` must not collide with any existing ID.
3. **Reverse layout naming & base_circuit grouping:** All 10 Autumn Ring layouts must share `"base_circuit": "Autumn Ring"` so World Circuits groups them under one circuit with `layout_count == 10`.
4. **Bumpiness & downforce_demand accuracy:** Autumn Ring Mini/Classic (`bumpiness: "low"`, `downforce_demand: "medium"`) vs East/West/GP (`bumpiness: "medium"`, `downforce_demand: "medium"`) must reflect the 25 m vs 66 m+ elevation split.
5. **Engine swap target/donor ID resolution:** All 10 new swaps in `data/engine_swaps_master.json` must reference valid `target_id` / `donor_id` strings present in `data/cars_master.json`.

---

### Task 1: Add Autumn Ring (10 Layouts) to Track Database

**Files:**
- Modify: `data/tracks_master.json`
- Test: `tests/test_db_catalog.py`

**Interfaces:**
- Consumes: `db.catalog.list_circuits`, `db.catalog.list_track_layouts`, `db.interface.TRACKS_DB`
- Produces: 10 new track entries in `data/tracks_master.json` with `"base_circuit": "Autumn Ring"`, `"country": "Japan"`, `"category": "original"`

- [ ] **Step 1: Write the failing test in `tests/test_db_catalog.py`**

```python
def test_autumn_ring_173_layouts_present():
    from db.catalog import list_track_layouts
    layouts = [t for t in list_track_layouts() if t.base_circuit == "Autumn Ring"]
    assert len(layouts) == 10
    names = {t.name for t in layouts}
    for expected in (
        "Autumn Ring",
        "Autumn Ring Reverse",
        "Autumn Ring - Mini",
        "Autumn Ring - Mini Reverse",
        "Autumn Ring - East",
        "Autumn Ring - East Reverse",
        "Autumn Ring - West",
        "Autumn Ring - West Reverse",
        "Autumn Ring - Grand Prix",
        "Autumn Ring - Grand Prix Reverse",
    ):
        assert expected in names
    assert all(t.country == "Japan" and t.continent == "Asia-Oceania" for t in layouts)
```

- [ ] **Step 2: Run test to verify it fails**
Run: `pytest tests/test_db_catalog.py::test_autumn_ring_173_layouts_present -v`
Expected: FAIL (`assert 0 == 10`)

- [ ] **Step 3: Append 10 Autumn Ring entries to `data/tracks_master.json`**
Use unique unused string IDs (`"17301"`–`"17310"`).

- [ ] **Step 4: Run test to verify it passes**
Run: `pytest tests/test_db_catalog.py -v`
Expected: PASS

- [ ] **Step 5: Commit**
`git add data/tracks_master.json tests/test_db_catalog.py && git commit -m "feat(db): add Autumn Ring (10 layouts) from GT7 Update 1.73"`

---

### Task 2: Add 7 New Update 1.73 Vehicles to Car Database

**Files:**
- Modify: `data/cars_master.json`
- Test: `tests/test_db_catalog.py`

- [ ] **Step 1: Write the failing test in `tests/test_db_catalog.py`**
- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Append the 7 vehicles (`173001`–`173007`) to `data/cars_master.json`**
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**
`git add data/cars_master.json tests/test_db_catalog.py && git commit -m "feat(db): add 7 new cars from GT7 Update 1.73 (Spec IV Part 2)"`

---

### Task 3: Add Update 1.73 Engine Swaps to Swap Database

**Files:**
- Modify: `data/engine_swaps_master.json`
- Test: `tests/test_db_catalog.py`

- [ ] **Step 1: Write the failing test in `tests/test_db_catalog.py`**
- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Append Update 1.73 swaps referencing valid `target_id` / `donor_id` from `data/cars_master.json`**
- [ ] **Step 4: Run `pytest -q`**
- [ ] **Step 5: Commit**
`git add data/engine_swaps_master.json tests/test_db_catalog.py && git commit -m "feat(db): add Update 1.73 engine swaps (2JZ-GTE-GR86, 1JZ-GTE-Chaser)"`

---

### Task 4: Update Wiki (`wiki/circuits/autumn-ring.md`, `wiki/patches/gt7-physics-eras.md`, `index.md`, `log.md`)

**Files:**
- Create: `wiki/circuits/autumn-ring.md`
- Modify: `wiki/patches/gt7-physics-eras.md`
- Modify: `wiki/index.md`
- Modify: `wiki/log.md`

- [ ] **Step 1: Create `wiki/circuits/autumn-ring.md`**
- [ ] **Step 2: Update `wiki/patches/gt7-physics-eras.md`**
- [ ] **Step 3: Update `wiki/index.md` and `wiki/log.md`**
- [ ] **Step 4: Commit**
`git add wiki/circuits/autumn-ring.md wiki/patches/gt7-physics-eras.md wiki/index.md wiki/log.md && git commit -m "docs(wiki): document GT7 Update 1.73 (Spec IV Part 2) and Autumn Ring"`
