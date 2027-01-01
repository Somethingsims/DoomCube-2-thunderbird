# Stage 2 — Component Purchase List

Items not in the West3D kit that must be sourced before Stage 2 assembly.

| Item | Vendor | SKU / Notes | Status |
| ------ | -------- | ------------- | -------- |
| Phaetus Rapido 2 Plus UHF PT1000 | Phaetus direct | UHF variant; V6 nozzle thread; PT1000 thermistor; 350°C ceiling; Black | ✅ Received 2026-08-08 |
| Undertaker Tungsten Carbide Nozzle | Fabreeko / West3D | West3D also lists it (checked 2026-12-24): V6 style, Traditional. Suggested size 0.6 for PA-CF; the Rapido 2 UHF listing includes a V6 plated copper and a V6 hardened steel nozzle, so the first prints don't depend on it | To purchase |
| Beacon probe (current RevH) | Beacon3D | One probe — Contact/TrueZero is a free firmware feature, not a variant. West3D lists it as "Beacon H Normal", the version its listing recommends for Stealthburner (not Low Profile). Beacon warns against the BTT Pi and Manta; the Pi 4B is fine | To purchase |
| X carriage for the Monolith gantry | Printed, black ABS | MGN12H, Stealthburner mount, clears the Monolith belt clamp. Adapted in CAD 2026-12-29, STLs in `../output/x-carriage/` | **Ready for a test print** |
| Vitalii3D CNC Carriage Mount | West3D | Stealthburner-compatible, 6061 aluminum, MGN12 | Fallback for the row above; Monolith fit not confirmed |
| Beacon adapter for Vitalii3D mount | Printables #1227654 | Printable; only needed if CNC carriage adopted | Future — TBD |

## Toolhead — Stealthburner (Voron Design)

**Confirmed configuration:** Stealthburner + Rapido 2 Plus UHF PT1000 + G2E + Beacon + Nitehawk SB

| Criteria | Status |
|----------|--------|
| Rapido 2 Plus UHF | ✅ Official Phaetus SB mount adapter included |
| G2E extruder | ✅ Native CW2-interface drop-in for Stealthburner |
| Beacon probe | ✅ Community mounts on Printables |
| Nitehawk SB board | ✅ Already included in LDO Rev D+ kit |
| StealthChanger backplate | ✅ Stealthburner backplate in DraftShift/StealthChanger repo |
| Vitalii3D CNC MGN12 carriage | Fits Stealthburner; Monolith belt path not confirmed |

**STL source:** https://github.com/VoronDesign/Voron-Stealthburner

## SexBall Probe — Tool Offset Calibration (Stage 4; hold until the toolchanger is chosen)

Used for automated XYZ offset calibration across all 6 tools. Mounts on the bed frame via T-nut. Run once per tool add/change.

| Item | Source | Notes | In Kit? |
| ------ | -------- | ------- | --------- |
| M5×30mm shaft (threaded end) | AliExpress | 1× | No — purchase |
| M5×12mm threaded ball | AliExpress | 1× | No — purchase |
| 8×10×5mm brass bushing | AliExpress / hardware | 1× | No — purchase |
| SexBolt Z-Endstop (fully assembled) | West3D | bushing variant with Omron switch — correct type for SexBall. Kit Z endstop set aside (Beacon handles Z homing). | No — purchase |
| M2×10 self-tapping screws | Kit | 2× (43 in kit) | Yes |
| M3×25 SHCS | Kit | 2× (12 in kit) | Yes |
| M3 hammer nuts | Kit | 2× (75 in kit) | Yes |
| SexBall Endstop Block | LDO GitHub STL | Print in ABS/ASA | No — print |

**Note:** If the LDO StealthChanger kit is purchased for Stage 4, all SexBall hardware is included — check before ordering AliExpress parts.

## Beacon Contact Note (2026-07-05)

**Correction:** there is no "Standard vs Contact" hardware variant — buy one standard Beacon probe (current RevH). **Contact / TrueZero is a free firmware feature** enabled via a `beacon_klipper` update.

- Contact gives true nozzle-tip Z=0 by low-force bed touch, self-recalibrating after nozzle swaps — a genuine win on this abrasive-nozzle PA-CF build (Undertaker carbide, orifice changes).
- Requires only: Beacon rigidly mounted near the hotend, over a metal bed. The spacer bar for the adapted X carriage covers the mount.
- Beacon's role here stays bed mesh + Z homing; TAP owns per-tool Z in the multi-tool config. Using Contact is a config decision, not a purchase.

Ref: docs.beacon3d.com/contact — see decisions.md 2026-07-05.

## What's In the Kit (do not repurchase)

| Item | Notes |
| ------ | ------- |
| Nitehawk SB | In kit; T0 toolhead board (Stealthburner) |
| Leviathan v1.2 | In kit; confirmed |
| Galileo 2 G2E | Ordered from West3D |
| Titanium backers 350mm | Ordered from West3D |
| E3D Revo HF | In kit; removed by user — set aside |
| CW2 extruder motor | In kit; not used with G2E — set aside |
| Beefy Front Idlers (BFI) V2.4 | Free add-on with West3D (BDF Kit). **Not used:** the Monolith kit has its own 2WD front idlers (decisions.md 2026-12-23). Spare |
| Beefy Z Idlers (BZI) V2.4 | Free add-on with West3D (BDF Kit). **Not used:** DoomCube's printed Z idlers are used, at the top of the frame (decisions.md 2026-12-30). Spare |
