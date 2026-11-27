# DXF numbering index — Monolith sheet metal (V2, AWD, 9mm, 350mm)

> **Not used (2026-09-26):** the build uses the LDO Monolith CNC kit (milled plates). These DXFs were prepared for a SendCutSend order that was never placed. Kept as an alternative/reference only. See decisions.md 2026-09-26.

| # | File | Thickness | Qty needed |
|---|---|---|---|
| 01 | XY_joint_a | 3–3.2mm | 2 |
| 02 | XY_joint_b | 3–3.2mm | 2 |
| 03 | XY_joint_c (9mm) | 3–3.2mm | 2 |
| 04 | front_motor_mount_a | 4.7–5mm | 2 |
| 05 | front_motor_mount_b | 4.7–5mm | 2 |
| 06 | rear_motor_mount_a | 4.7–5mm | 2 |
| 07 | rear_motor_mount_b | 4.7–5mm | 2 |
| 08 | tensioner_a | 4.7–5mm | 2 |
| 09 | tensioner_b | 4.7–5mm | 2 |
| 10 | tensioner_c | 4.7–5mm | 2 |
| 11 | spacer_a | 2.5mm×2 or 5mm | 14 |
| 12 | spacer_b | 2.5mm×2 or 5mm | 2 |
| 13 | spacer_c | 2.5mm×2 or 5mm | 4 |

Quantities verified from the STEP assemblies (front/rear motor mount + X-axis), not the configurator's bom.csv (which only lists hardware, not plates).

Both header fixes ($MEASUREMENT for mm/inch, mirrored-hole correction on 4 files) are already applied to these numbered files. Pre-fix originals are in `pre-measurement-fix-backup/` and `originals-with-hole-offset-bug/`.
