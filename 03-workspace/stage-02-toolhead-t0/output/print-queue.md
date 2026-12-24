# Print Queue - Build-Specific Parts

**Last updated:** 2026-12-23 (all parts black ABS, accents included; colours at the post-test rebuild)

> Stage 1 parts: `stage-01-frame-gantry-build/output/print-staging/README.md` is the master list (updated 2026-12-23).
All structural parts: black ABS, 0.4mm nozzle, 0.2mm layer height, 4 perimeters, 40% infill unless noted.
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

> Note: the carriage isn't chosen yet. It has to work with the Monolith's 9mm belt path (questions.md).

### Build tools, frame and gantry parts (Stage 1)

All Stage 1 printed parts (build tools, DoomCube, Monolith, stock R2, Thunderbird skirts) are listed with status in `stage-01-frame-gantry-build/output/print-staging/README.md`. This file only covers the toolhead and Stage 4.

---

## Phase 3 - Toolchanger Expansion (Stage 4)

> System reopened 2026-12-21 (decisions.md). The list below is the StealthChanger version.

Parts needed for the multi-tool expansion. Do not print until Stages 1-3 are complete and the single-tool build is tuned.

Key Stage 4 print groups:
- ModularDock row parts
- StealthChanger shuttles and backplates
- CableManagement umbilical parts
- Tool offset calibration parts

See `stage-04-toolchanger/` for the active implementation plan.
