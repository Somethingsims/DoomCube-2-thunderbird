# LDO Monolith kit CAD (2WD, FT, 9 mm)

Downloaded 2026-11-10 and used to build `Gantries/Monolith Gantry (Vorlong)` in Project Thunderbird.

| File | Source |
| --- | --- |
| `Front_left/right_LDO_2WD_V2_9mm.step` | github.com/Monolith3D/LDO_Monolith_Gantry_Kits `CAD/Front_left`, `CAD/Front_right` |
| `Rear_left/right_LDO_V2_9mm_0_FT.step` | same repo, `CAD/Rear_left`, `CAD/Rear_right` (FT = Full Travel) |
| `XY_left/right_LDO_2WD_9mm.step` | same repo, `CAD/XY_left`, `CAD/XY_right` |
| `Z_joint_LDO_Milled_V2_9mm_S_FT.step` | same repo, `CAD/Z_joint` (milled Z-joint kit, single carriage) |
| `Extrusions_*.step`, `Belt_path_9mm_2WD_FT_FT.step` | github.com/Monolith3D/Monolith_Gantry `CAD/` (reference only, not imported) |
| `CF_tube_mounting_v6.step` + README | github.com/Monolith3D/MISC `CF_tube_mounting` (20x20 CF tube, the Carbonara mounting) |

License: CC BY-NC-SA 4.0 (Monolith3D).

## Placement in Thunderbird

The corner files share one frame, laid out at 250 size: Y extrusion centers at x = ±195, Z-joint carriages at y = ±179. Thunderbird is Z-up with front at −Y. Offsets used (mm):

| Part | X | Y | Note |
| --- | --- | --- | --- |
| Front corners | ±50 | −150 | −50 for 350, −100 for Vorlong |
| Rear corners | ±50 | +50 | |
| XY joints | ±50 | −57.5 | carriages centered on the Y rails (mid travel) |
| Z joints | front right as is (+50, −150); front left one copy at −440; rears turned 180° about Z | | one part used at all 4 corners |

Checked: Z-joint carriages land on Thunderbird's Z rails at all 4 corners; no overlap with the frame verticals or Z rails; every T-nut lands in an extrusion or beam slot.

Extrusions and rails reuse the parts already in Thunderbird, so they match the frame (same models and appearance):

| Group in Thunderbird | Part | Placed at (mm) |
| --- | --- | --- |
| `Gantry Outer Extrusions (Monolith)` | `HFSB5-2020-550 (1)` x2 | x ±245, y −325..225 |
| | `HFSB5-2020-340 v2 (1)` (rear, FT) | y 239..259 |
| `Y Rails (Monolith)` | `MGN09H1R500Z0HM_FILE (1)` x2 | on the inner faces of the Y extrusions (x ±235), y −300..200, top facing in |
| `X Gantry (Carbonara)` | `MGN12H1R400Z0HM_FILE` | front face of the beam, y −52..−44 |
| | Carbonara beam body: 20x20 tube, 1.5 mm wall, 430 long, 2 mm outer corner radius (radius assumed), "Carbon Fiber - Plain" | y −44..−24 |

These are extra placements of the same components the Mantis and Afterburner gantries use, so editing one edits all. Belts are not modeled (the repo belt path is a 250 loop). Fusion note: `addExistingComponent` can store a different transform than the one passed in, and proxy overrides are lost on save. All placements here are stored transforms (fixed 2026-11-10, v36).
