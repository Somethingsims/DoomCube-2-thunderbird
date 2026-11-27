# Print Queue - Build-Specific Parts

**Last updated:** 2026-11-27 (Stage 1 sections marked superseded)

> Stage 1 parts are staged and ready to slice: see `stage-01-frame-gantry-build/output/print-staging/` for the consolidated, sourced set of STLs (with material/nozzle spec per part).
All structural parts: ABS or ASA, 0.4mm nozzle, 0.2mm layer height, 4 perimeters, 40% infill unless noted.
`[a]` prefix = accent color. `[tpu]` prefix = TPU required.

Legend: ✅ staged and ready to slice · included in kit (verify condition) · deferred (style/decision pending, not needed yet) · blocker

---

## Phase 1 - Initial Build (Stages 1-2)

Parts needed before or during LDO kit assembly and toolhead build. Print these first.

### Toolhead - Stealthburner + Rapido 2 Plus UHF + G2E + Beacon + Nitehawk SB

**Must be printed before toolhead assembly.**

Source: [VoronDesign/Voron-Stealthburner](https://github.com/VoronDesign/Voron-Stealthburner)

Note: LDO kit includes pre-printed Stealthburner parts; verify which are usable before printing replacements.

#### Stealthburner Body

| Part | Qty | Color | Status |
|------|-----|-------|--------|
| Stealthburner main body | 1 | Primary | Included in LDO kit - verify condition |
| Stealthburner cowl/front duct | 1 | Primary | Included in LDO kit - verify condition |
| G2E extruder housing | 1 | Primary | Included in G2E kit (West3D) |
| Stealthburner accent parts (logo insert, latch, etc.) | varies | Accent | Included in LDO kit |

#### Beacon Mount for Stealthburner

No official Beacon mount in stock Stealthburner repo; use a community mount from Printables.

| Part | Qty | Color | Status |
|------|-----|-------|--------|
| Beacon mount for Stealthburner | 1 | Primary | Need to source for stock carriage |

> Note: carriage is stock printed for the initial build. Vitalii3D CNC carriage is a future upgrade.

### Build Tools (print before assembly)

| Part | Source | Qty | Status |
|------|--------|-----|--------|
| Extrusion jig (squareness) | Build Help/Voron 2.4 Extrusion Jig | 4 | ✅ Staged — `print-staging/08-build-tools/` |
| Z Locks (gantry install helpers) | Build Help/Z Locks by tallman5 | 3 (150mm for 350 build) | ✅ Staged — `print-staging/08-build-tools/` |
| Belt tension meter | Build Help/Belt Tension Meter by Kruppes | 1 | ✅ Staged — `print-staging/08-build-tools/` (100% infill required) |
| Pulley alignment jig | Stock Voron 2.4 repo | 1 | ✅ Staged — `print-staging/08-build-tools/` |

---

## Phase 2 - Frame Mods (Stage 1 reference)

Parts needed for Vorlong and DoomCube-2 frame modifications. Print before frame assembly. See [frame-spec-vorlong.md](../../stage-01-frame-gantry-build/input/frame-spec-vorlong.md) and [frame-spec-doomcube.md](../../stage-01-frame-gantry-build/input/frame-spec-doomcube.md).

> Hold: do not print dderg XY joints or other Monolith/AWD parts yet. Those are Stage 4 items now.

### Vorlong +100mm Y - Skirts Only

The Vorlong mod is only 4 skirt STLs. Stock V2.4 skirts are superseded and must not be printed.

| Part | Filename | Qty | Color | Status |
|------|----------|-----|-------|--------|
| Side skirt A (350+100y) | `side_skirt_a_350_+100y_x2.stl` | 2 | Primary | ✅ Staged — `stage-01-frame-gantry-build/output/print-staging/04-vorlong-skirts/` |
| Side skirt B (350+100y) | `side_skirt_b_350_+100y_x2.stl` | 2 | Accent | ✅ Staged — same folder |

### DoomCube-2 - Main Frame Parts

> **Superseded 2026-11-10:** the Stage 1 print set is now `stage-01-frame-gantry-build/output/print-staging/README.md` (Thunderbird parts only). The staging folders named in this section (`02-doomcube-z-drive-mounts`, `05-monolith-z-joints`, `07-deck-supports`, `_pending-remodel`) were moved to `_removed-from-staging-2026-11-10/` or resolved. The printed Monolith Z joints are not used (milled joints instead). Rows kept for history.

All STLs from https://github.com/FrankenVoron/DoomCube-2 - filter for 350mm build + HFSR5-404020 profile.

| Part | Qty | Color | Status |
|------|-----|-------|--------|
| Z drive mounts (DoomCube-specific, 350mm) | 4 sets | Primary | ✅ Staged — `print-staging/02-doomcube-z-drive-mounts/` |
| Corner blocks - upper | 4 | Primary | ✅ Staged — `print-staging/01-doomcube-corners/` |
| Corner blocks - lower | 4 | Primary | ✅ Staged — `print-staging/01-doomcube-corners/` |
| Skirts - style TBD | varies | Primary + Accent | Blocker — style decision deferred until after tuning |
| Panel frame edges + clips | 12 files | Primary | ✅ Staged — `print-staging/03-doomcube-panel-frame/` |
| Side-panel skirt flange — center piece | 6 | Accent | ⛔ Blocked — being remodeled +100mm (Vorlong Y); end pieces staged, center pulled to `_pending-remodel/` |
| Side/deck inner-frame edge — center piece | 14 | Accent | ⛔ Blocked — shared rail spans side panels **and** both decks (top+bottom); being remodeled +100mm, pulled to `_pending-remodel/` |

**2026-09-29 remodel in `Project Thunderbird` (Fusion, not yet exported):** only the front-to-back pieces get longer. Skirt flange center: 4 of the 6 become 246 mm (side panels, top + bottom), 4 holes evenly spaced at −65/11.67/88.33/165 (76.67 mm); the 2 rear-panel ones stay 146 mm. Inner-frame center: 4 become 262 mm (front-to-back rails of both decks), 4 screws evenly spaced at −70/10/90/170 (80 mm); the other 10 (deck front/back rails, vertical side-panel rails) stay 162 mm. Confirm these counts, then export STLs and restage.

**2026-09-30 check of `Project Thunderbird`:** panel frames are done. Still to lengthen: the side skirt center pieces (custom style, all skirt sets in the model are still stock 350). 4 side sections (top/bottom, left/right), each 164 + 146 + 164 mm; the center becomes 246 mm to match the flange center. Front/rear skirt sections, display and power-inlet sections, and the 164 mm skirt ends stay stock. The Vorlong stock-frame skirts in `04-vorlong-skirts/` are not used with the DoomCube skirts. Bed rails: the 570 mm order is correct (checked 2026-09-30 against the V2.4 manual p18-20: bed rails are A extrusions with corner brackets on the ends that bolt on top of the front/rear bottom extrusions). The model's 600 mm rails (DoomCube CAD modeled them as 510 over the frame) are wrong and should be 570.
| Door hinges | 6 | Primary | Deferred — printed vs. Misumi HHPSN5-SET decision pending |
| Door handles | 4 | Accent | Deferred with rest of door hardware (STL exists locally, not staged) |
| Door latches | 2 | Accent | Deferred — no STL sourced yet |

### Monolith Gantry - Z-Joints + Deck Support

> **Superseded 2026-11-10:** the Stage 1 print set is now `stage-01-frame-gantry-build/output/print-staging/README.md` (Thunderbird parts only). The staging folders named in this section (`02-doomcube-z-drive-mounts`, `05-monolith-z-joints`, `07-deck-supports`, `_pending-remodel`) were moved to `_removed-from-staging-2026-11-10/` or resolved. The printed Monolith Z joints are not used (milled joints instead). Rows kept for history.

**Updated 2026-09-11 (corrected 2026-09-26):** Stage 1 now builds directly on the LDO Monolith CNC gantry (CNC-milled, 2WD) — the stock LDO gantry step is skipped. The stock Z-joints and XY-joints previously listed here are **obsolete**: Z-joints are replaced by the Monolith Z-joints below, and the Monolith XY joints are CNC-milled parts in the LDO kit (not printed). The old `print-staging/05-stock-z-joints/` and `06-stock-xy-joints/` folders are left for reference only and are not part of the current print plan. LDO 4mm deck support is unaffected by the gantry swap.

| Part | Qty | Status |
|------|-----|--------|
| Monolith Z-joints (Hybrid_V2_Z_joint a/b) | 4 | ✅ Staged — `print-staging/05-monolith-z-joints/` (drive-agnostic — same part for 2WD/AWD) |
| Deck supports | 8 | ✅ Staged — `print-staging/07-deck-supports/` (4mm variant per LDO build notes, not 3mm) |

---

## Phase 3 - StealthChanger Expansion (Stage 4)

Parts needed for the multi-tool expansion. Do not print until Stages 1-3 are complete and the single-tool build is tuned.

Key Stage 4 print groups:
- ModularDock row parts
- StealthChanger shuttles and backplates
- CableManagement umbilical parts
- Tool offset calibration parts

See `stage-04-toolchanger/` for the active implementation plan.
