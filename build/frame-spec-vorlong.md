# Frame Mod — Vorlong +100mm Y

**Status:** Ordered 2026-08-08 (Misumi extrusions, uxcell rails). Panels: see frame-spec-doomcube.md
**Mod:** Vorlong +100mm Y (TheSin- / DraftShift StealthChanger UserMods)
**Reference:** [DraftShift/StealthChanger — Vorlong +100y](https://github.com/DraftShift/StealthChanger/tree/main/UserMods/TheSin-/Vorlong_%2B100y)
**Constraint:** Full 350mm XYZ print volume must be preserved

---

## Why Vorlong

> The docking figures in this file come from StealthChanger, the system planned when the frame was chosen. The toolchanger was reopened 2026-12-21, and the frame is built to this size either way: any changer has to dock within the 100 mm (`build/stage-4-awd-toolchanger.md`). StealthChanger notes: `reference/documentation/stealthchanger-plan.md`.

StealthChanger front-docks tools at the front of the printer. The gantry needs forward clearance to mate with parked tools. Two documented approaches:

- **DoorBuffer** — a printed crossbar that attaches to the existing front frame, recovering some forward space without modifying the frame. Compatible with ModularDock (incompatible with "stubby" dock variant). Simpler, smaller footprint.
- **Vorlong +100mm** — replaces 6 Y-direction frame extrusions, 2 gantry crossmember extrusions, and 2 Y rails. Full 100mm of additional forward depth. Larger footprint, more margin.

**Decision: Vorlong.** Full 100mm forward extension rather than DoorBuffer's partial recovery.

> **Note:** The extra 100mm of forward space also benefits a future AWD gantry upgrade (Stage 4) by improving belt geometry and motor clearance — but AWD is not a driver for this decision.

**Clarification on ModularDock frame variants:** The "standard frame" vs "short frame" choice in ModularDock refers to **dock height** (short frame is incompatible with taller toolheads like Stealthburner/XOL), not to whether you have Vorlong or DoorBuffer. Both standard and short frame docks can be used with either Vorlong or DoorBuffer.

---

## Front Clearance — Resolved

From the StealthChanger reference Klipper config (`Toolhead_T0.cfg`):

```ini
params_park_y: -71.0
params_sc_path: [{'y':9.5,'z':4}, {'y':9.5,'z':2}, {'y':5.5,'z':0}, {'y':0,'z':0}, {'z':-10,'y':0}, {'z':-10,'y':16}]
```

Tools park at **Y = −71mm** — 71mm forward of the front edge of the build plate (Y=0). The gantry approaches from inside the frame, mates at Y=−71, then retreats.

**Vorlong +100mm provides ~29mm of margin beyond the minimum 71mm required.** That margin covers:

- Physical front extrusion width (~20mm)
- Dock body depth and hardware clearance in front of the extrusion

**Conclusion: +100mm is appropriately sized — not over-compensating.** The 29mm margin is intentional clearance, not waste. A smaller extension (e.g. +80mm) would leave only 9mm of margin after the 71mm gantry travel, which is insufficient once the extrusion and dock body depth are accounted for.

> Cross-reference with frame-spec-doomcube.md — both mods share the same panel order and must be reviewed together before ordering.

---

## Stock Frame Geometry

| Extrusion | LDO P/N | Length | Qty | Role |
|-----------|---------|--------|-----|------|
| A | LDO-V2.4F350-2020T-470A | 470mm | 10 | 4× top frame, 4× bottom frame, 2× bed rails |
| B | LDO-V2.4F350-2020T-530B | 530mm | 4 | Vertical corner uprights |
| C | LDO-V2.4F350-2020-450C | 450mm | 2 | Cross members (deck/mid-frame) |
| D | LDO-V2.4F350-2020T-430D | 430mm | 1 | Specific cross member |
| E | LDO-V2.4F350-2020T-340E | 340mm | 1 | Specific cross member |

**Y-direction A extrusions** (front-to-back frame sides) = 6 of the 10 A extrusions: 2 top frame, 2 bottom frame, 2 bed rails. All run front-to-back and must extend with Vorlong.
**Gantry crossmembers** = 2 extrusions (450mm) that the gantry X-axis rides on along the Y rails — these also extend with Vorlong.
**Y linear rails** = 2× LDO-SLR9H-400Z0 (MGN9H, 400mm).

---

## What Changes — Vorlong +100mm Y

Per official Vorlong README (TheSin- / DraftShift UserMods, 350mm build):

| Item | Stock | Vorlong | Qty changed |
|------|-------|---------|-------------|
| Y-direction A extrusions (frame sides + bed rails) | 470mm | **570mm** | **6** |
| Gantry crossmember extrusions | 450mm | **550mm** | **2** |
| Y linear rails (MGN9H) | 400mm | **500mm** | 2 |
| GT2 belt per side | 2000mm | **2200mm** | 2 belts |
| Side panels (clear acrylic) | 483×503×3mm | **583×503×3mm** | 2 |
| Top panel (clear acrylic) | 483×483×3mm | **583×483×3mm** | 1 |
| Bottom + deck panels (horizontal) | square | **+100mm Y** | — |
| Front-to-back frame depth (external) | ~510mm | **~610mm** | +100mm |
| Y print volume | 350mm | **350mm** | unchanged ✓ |

> **Belt note:** +200mm **per belt** (not total) — 2000mm → 2200mm each side. The build now uses 9mm belts (Monolith, bundled with the 2026-09-11 order; the LDO kit also lists 6m of 9mm Gates belt). Measure before assembly — see questions.md.

### X-axis — no change

Stealthburner is **Standard / 60mm-class** per stealthchanger.com toolhead listing (Rapidoburner, the earlier candidate, was ruled out 2026-05-29 — same 60mm dock class, so the math is unchanged). Capacity formula:

```text
(Front extrusion − 40mm) ÷ (dock width + 5mm spacing)
(470mm − 40mm) ÷ (60mm + 5mm) = 430 ÷ 65 = 6.61 → 6 tools ✓
```

**6 tools fit on the stock 470mm front extrusion. No X extension required.**

> **Open (2026-09-26):** the StealthChanger FAQ clipping lists Stealthburner at 76mm per tool, which gives 5 tools on 470mm. It only matters if StealthChanger is chosen.

### Z-axis — no change

Vorlong itself needs no Z frame change. This build uses 580 mm uprights anyway, for the full 350 mm of Z with the Monolith gantry (decisions.md 2026-12-30). A riser under the top door and later a tophat are separate upgrades with no change to the frame (`plan/top-section-plan.md`).

---

## What Does NOT Change (Vorlong only)

| Component | Notes |
|-----------|-------|
| B extrusions (530mm ×4) | Vertical uprights — handled by DoomCube mod, see frame-spec-doomcube.md |
| A extrusions — X direction (470mm ×4) | Left-right frame members (top + bottom), unchanged |
| C, D, E extrusions | Cross members, unchanged |
| X rail (MGN12, 400mm) | X travel unchanged |
| Z rails (MGN9H, 400mm ×4) | Z travel unchanged |
| X/Z belts, pulleys | Unchanged |
| Bed plate, heater, Z assembly | Unchanged |
| Electronics bay | Unchanged |

---

## What to Order

> **Clearance to order — RESOLVED (2026-06-14).** Front-clearance sizing (Y=−71mm park, +100mm appropriate) and panel DXFs are both done. Extrusion order is ready. Finish decision: **keep mixed** (black new extrusions + grey LDO stock X-members) — no extra extrusions ordered.

### Extrusions — 8 kit extrusions replaced

Per official BOM: 6 frame A extrusions + 2 gantry crossmember extrusions. Set aside stock pieces — may be useful for Stage 4 jigs or AWD support.

| Item | Stock length | New length | Qty | Misumi P/N | Notes |
|------|-------------|------------|-----|------------|-------|
| 2020 frame extrusion (Y frame sides + bed rails) | 470mm | **570mm** | **6** | **HFSB5-2020-570-TPW** | Black anodized. `-TPW` = Misumi tapped-both-ends machining — required for standard Voron **blind joints** to the verticals. |
| 2020 gantry crossmember extrusion | 450mm | **550mm** | **2** | **HFSB5-2020-550** | Black anodized, **plain ends** (no suffix). These carry the Y rails and mount via roll-in M5 T-nuts, not blind joints — do **not** order tapped. |

> **P/N correction (2026-06-14):** Part numbers taken directly from the official Vorlong +100y BOM (DraftShift/StealthChanger UserMods/TheSin-). The six frame extrusions carry the `-TPW` tapped-ends suffix; the two gantry crossmembers are plain. This resolves the earlier ambiguity where the table said "both ends tapped M5" for all eight while the hardware list called for roll-in T-nuts — the T-nuts (M5×16 BHCS + roll-in) are for the two plain crossmembers and panel mounting, **not** the six tapped frame members.

### Linear Rails — 2 Y rails replaced

| Item | Length | Qty | Profile | Supplier |
|------|--------|-----|---------|---------|
| MGN9H linear rail | **500mm** | **2** | MGN9H (H / wide carriage) | ✅ Ordered 2026-08-08 — Amazon, uxcell 2-pack |

> **Rail sourcing (2026-06-14):** Fabreeko, West3D, and KB3D only stock MGN9H in Voron kit lengths **300/350/400mm** — none carry 500mm (it's not a stock Voron size). Source the 500mm Y rails from **Robotdigg (Amazon, US)** or **HTA3D (EU)**, or genuine HIWIN MGN9H 500mm from an industrial distributor. No pre-made *high-temp* 500mm MGN9H exists in this class.
>
> **Hot-chamber re-lube:** This build runs a hot chamber for Nylon/PA-CF. Buy a standard 500mm rail, then displace the factory shipping oil and re-pack with high-temp grease (e.g. Polyurea PS, rated ~120°C). That is essentially what the "high-temp" premium rails are — metal recirculation caps + high-temp grease. Do **not** install on factory oil. Confirm **H** carriage (not C); single-block (not MGN9H-2).

### Additional Hardware

| Item | Qty | Use |
|------|-----|-----|
| M5×16 BHCS | 16 | Blind joints for 8 new extended extrusions |
| T-nut, Roll-in, 2020, M5 | 16 | New blind joints |
| T-nut, Hammer Head, 2020, M3 | ~20 | Panel mounting on extended section |

---

## Panels

Panels for the Vorlong extension must use **DoomCube DXF files as the base** (not standard Voron panel dimensions) because the DoomCube mod changes the panel mounting system. See frame-spec-doomcube.md for panel details.

Do NOT calculate or order panels from Vorlong dimensions alone.

---

## Build Strategy

Since the kit hasn't been assembled yet, build the extended frame from the start:

1. Sort extrusions on arrival. Identify the 6 frame A extrusions (470mm) and 2 gantry crossmember extrusions (450mm). Label and set aside — do not build with them.
2. Substitute 570mm extrusions for the 6 frame A positions when building top and bottom frame rectangles.
3. Substitute 550mm extrusions for the 2 gantry crossmember positions during gantry assembly.
4. Install 500mm MGN9H Y rails during gantry assembly.
5. Skirts: use the Thunderbird Leaf skirts (`print/08-leaf-skirts/`). The Vorlong skirts are retired because they don't fit the DoomCube corners.
6. Order custom panels after DoomCube DXF modifications are done — use Vorlong DXF files as starting point, then apply DoomCube panel groove adjustments.

**Squareness check:** Frame is now rectangular (470mm × 570mm in XY). Top face diagonal = √(470² + 570²) = **738.8mm** — both diagonals must match.

---

## Open Items

| Item | Action |
|------|--------|
| **Dock Y depth** | ✅ Resolved — StealthChanger reference config (`Toolhead_T0.cfg`) confirms tools park at Y=−71mm. +100mm provides ~29mm margin beyond the 71mm gantry travel requirement, covering front extrusion width and dock body depth. |
| Front clearance sizing | ✅ Resolved — +100mm is appropriately sized, not over-compensating. Confirmed via Y=−71mm reference config analysis above. |
| Belt surplus check | 9mm belts now (Monolith). Need ~2200mm per AB belt; measure the bundled 9mm belt + kit 9mm belt before assembly. Tracked in questions.md. |
| Vorlong STLs | ✅ Not needed: the Thunderbird Leaf skirts replace the Vorlong skirts |
| ModularDock frame height | "Standard frame" vs "short frame" is about **tool height compatibility**, not Vorlong. Stealthburner/XOL require standard frame. Only matters if StealthChanger is chosen. |
