# Stage 2 — Component Purchase List

Items not in the West3D kit that must be sourced before Stage 2 assembly.

| Item | Vendor | SKU / Notes | Status |
| ------ | -------- | ------------- | -------- |
| Phaetus Rapido 2 Plus UHF PT1000 | Phaetus direct | UHF variant; V6 nozzle thread; PT1000 thermistor; 350°C ceiling; Black | ✅ Received 2026-08-08 |
| Undertaker Tungsten Carbide Nozzle | Fabreeko / West3D | West3D also lists it (checked 2026-12-24): V6 style, Traditional. Suggested size 0.6 for PA-CF; the Rapido 2 UHF listing includes a V6 plated copper and a V6 hardened steel nozzle, so the first prints don't depend on it | To purchase |
| Beacon probe (current RevH) | Beacon3D | One probe — Contact/TrueZero is a free firmware feature, not a variant. West3D lists it as "Beacon H Normal", the version its listing recommends for Stealthburner (not Low Profile). Beacon warns against the BTT Pi and Manta; the Pi 4B is fine | To purchase |
| X carriage for the Monolith gantry | Printed, black ABS | MGN12H, Stealthburner mount, clears the Monolith belt clamp. Adapted in CAD 2026-12-29, STLs in `print/toolhead/x-carriage/` | **Ready for a test print** |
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
| Vitalii3D CNC MGN12 carriage | Fits Stealthburner; Monolith belt path not confirmed |

**STL source:** https://github.com/VoronDesign/Voron-Stealthburner

## Beacon Contact Note (2026-07-05)

**Correction:** there is no "Standard vs Contact" hardware variant — buy one standard Beacon probe (current RevH). **Contact / TrueZero is a free firmware feature** enabled via a `beacon_klipper` update.

- Contact gives true nozzle-tip Z=0 by low-force bed touch, self-recalibrating after nozzle swaps — a genuine win on this abrasive-nozzle PA-CF build (Undertaker carbide, orifice changes).
- Requires only: Beacon rigidly mounted near the hotend, over a metal bed. The spacer bar for the adapted X carriage covers the mount.
- Beacon's role here is bed mesh and Z homing. How each tool gets its Z 0 is decided with the toolchanger (Stage 4). Using Contact is a config decision, not a purchase.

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
