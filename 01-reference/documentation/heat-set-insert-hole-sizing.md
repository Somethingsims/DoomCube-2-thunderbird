# Heat-Set Insert Hole Sizing Reference

**Source:** CNC Kitchen — *Are Our Heat-Set Insert Datasheets Wrong?* (2026-03-28)
**Video:** https://www.youtube.com/watch?v=B5g7R53hcH4

---

## Datasheet Hole Sizes (nominal / drilled)

| Insert | OD | Length | Pilot OD | Blind hole Ø | Min blind depth | Through-hole min wall |
|--------|-----|--------|----------|--------------|-----------------|-----------------------|
| M2.5 | 4.6mm | 4.0mm | 3.9mm | 4.0mm | 5mm | 1.6mm |
| M3 (short) | 4.6mm | 3.0mm | 3.9mm | 4.0mm | 4mm | 1.6mm |
| M3 (long) | 4.6mm | 5.7mm | 3.9mm | 4.0mm | 6.7mm | 1.6mm |
| M4 | 6.3mm | 4.0mm | 5.5mm | 5.6mm | 5mm | 2.1mm |
| M4 (long) | 6.3mm | 8.1mm | 5.5mm | 5.6mm | 9.1mm | 2.1mm |
| M5 | 7.1mm | 5.8mm | 6.3mm | 6.4mm | 6.8mm | 2.1mm |
| M5 (long) | 7.1mm | 9.5mm | 6.3mm | 6.4mm | 10.5mm | 2.6mm |
| 1/4" | 8.7mm | 12.7mm | 7.9mm | 8.0mm | 13.7mm | 3.3mm |

Datasheet values are for **perfectly drilled holes**. FDM-printed holes shrink below nominal.

---

## FDM Design Guidance

**Add 0.2–0.3mm to the datasheet hole diameter in CAD** to compensate for FDM shrinkage.

For M3 inserts specifically (extrapolate proportionally for other sizes):

| Actual hole size | Installation | Strength |
|-----------------|-------------|---------|
| < 3.9mm | Difficult — must pick up insert with iron; burrs on bottom | Highest (~100%) |
| ~4.0mm (datasheet) | Good — insert pre-seats cleanly, no burr | ~95% |
| ~4.2mm (sweet spot for FDM) | Ideal — easy pre-placement, no excess material | ~90% |
| > 4.3mm | Insert falls in; may not need iron | Drops sharply |
| 4.6mm (full OD) | No grip, near zero strength | ~0% |

**Sweet spot for FDM:** design holes at **datasheet diameter + 0.2mm** (e.g., 4.2mm CAD for M3). This lands the actual printed hole near 4.0mm, giving easy pre-seating and ~90% pull-out strength.

---

## Key Principles

- Strength comes from **mechanical interlock** between plastic and knurling — plastic flows into grooves, it does not bond to brass.
- The knurled section is slightly tapered — easier installation, prevents lower section from displacing material the upper section needs.
- If hole is too small: burrs pushed out the bottom can block bolt passage through the insert.
- If hole is too large: only partial knurl engagement, sharp strength loss.
- Drilled vs. as-printed holes follow the same strength curve, just shifted by ~0.25mm.

---

## Calibration Approach

Print a calibration strip with holes at 0.1mm increments. Find the diameter where the insert just pre-seats with light resistance — that's your machine-specific sweet spot. Redo per material if using materials with significantly different shrinkage (e.g., PA-CF vs. PLA).
