---
title: "StealthChanger — Support and FAQs"
source: "https://github.com/DraftShift/StealthChanger/wiki/Support-and-FAQs"
created: 2026-05-31
tags:
  - clippings
  - voron
  - stealthchanger
  - toolchanger
---

# StealthChanger — Support and FAQs

**Support Discord:** discord.gg/jJs73c6vSc

---

## FAQs

### Print quality check
After printing parts, verify that hex holes are proper hexes and very uniform. Misshapen holes indicate alignment issues during printing. Try slower print speeds.

### Compatible probes
TAP is baked into each tool as part of StealthChanger. No other probes are currently compatible.

### Tool capacity — how many tools fit?

Space requirements by toolhead type:
- Dragon Burner / Yavoth: **60mm per tool**
- Blackbird / Stealthburner / XOL: **76mm per tool**
- Gantry clearance: **20mm per side**

Formula:
```
(top bar measurement - 40mm) ÷ toolhead width = max tool count
```

### Tophat enclosure — required?
Optional for PLA-only builds. Required for ABS/ASA and high-temp materials.

Recommended tophat heights:
- 350 build: 250mm
- 300 build: 225mm
- 250 build: 200mm

### Preload adjustment
Preload is set with the two countersunk screws in the tool plate:
1. Screw fully in
2. Back out 1/4 turn at a time until self-engagement stops
3. Advance forward 1/4 turn

### QGL issues
- Ensure N52 magnets are installed
- Verify umbilicals are properly supported and correctly sized

### Low gantry travel (Voron V2)
Options to recover Z travel:
- Remove Z-belt covers
- Install rigid or low-profile Z-joints
- Use taller bed spacers

### Toolhead selection
The changer and tools are completely separate. Any officially supported toolhead works — choice is user preference.

### CAN bus setup
Use four-wire CAN connections with WAGO connectors for lighter umbilicals.

### PID tuning
Run a PID tune for each individual tool to prevent temperature stabilization delays during tool changes.

### Build volume loss
Calculate using dock position and tool dimensions. Refer to the reference image in the wiki.

---

## Build guide
Video series by ZombieHedgehog on YouTube (4 episodes).

## Alignment macros

| Macro | Function |
|-------|----------|
| `Tool_Align_Start` | Positions toolhead 100mm from dock |
| `Tool_Align_Test` | Tests dock/undock procedure |
| `Tool_Align_Done` | Retracts toolhead from dock |
