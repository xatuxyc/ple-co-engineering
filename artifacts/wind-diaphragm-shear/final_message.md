I've completed the package and verified it end to end. Here is the summary.

## Delivered

**`/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`** (91 KB) — exactly five files:

| file | content |
|---|---|
| `lateral_schedule.xlsx` | 9 sheets: DeckZones (12), ChordSchedule (12), Piers (73), ShearWalls (72 = 12 scenarios × 6 lines), Diaphragm (216 = 12 × 6 × 3 stations), Chords (144), Drift (24), Convergence (3), Cost (26 items) |
| `diaphragm_plan.dxf` | building grid in ft, all 7 spec layers (S-DIAP-SHEAR/ZONE, S-WALL-REAC, S-CHRD, S-COLL, S-GRID, S-ANNO-TEXT), both TRANSVERSE and LONGITUDINAL directions drawn and labelled, "ASD" on the face |
| `constraint_register.xlsx` | sheet `Register`, 134 rows across 21 corpus documents, every row clause- and number-checked against the source text |
| `calculations.pdf` | 8 pages, 8.5×11 portrait, sections 1–11 (wind pressures, parapet transfer, reactions, station shears, chords, shear walls/piers/embeds/tie-downs, acceptance limits, DIAPH-MT description, VE-1, convergence, design basis) |
| `design_basis.md` | Spec 01 33 00 §1.6 design-basis table (exact item names), governing-scenario table, 12 numbered conflict resolutions |

## Key results

- **Loads:** V = 115 mph, Kd 0.85, Kzt 1.19 (TS‑2026‑02), Ke = 0.867 (zg = 3941.02 ft) → **q_h = 28.745 psf**; q_p = 29.367/30.307 psf at the 31 ft parapet and 36 ft screen wall; everything reported ASD (0.6W), ω_d = 2.35.
- **As-built take-off:** 240×180 ft roof with the 60×40 generator-yard notch, 40×30 mechanical well, 63 IFC panels → 73 legs ≥ 2 ft, screen wall N108–N111 at **+36.00 ft** (x = 96→168), field-cut opening **S14** (legs 2.5 ft + 1.5 ft, the 1.5 ft leg neglected).
- **Analysis:** DIAPH‑MT 1.0 semi-rigid, Q4 2×2 Gauss, 12 G′, EAx 2900 / EAy 13 920 kip/ft; mesh L1 10 ft / **L2 5 ft (reporting)** / L3 2.5 ft; L2→L3 change in line-W W01 reaction **0.24 %** (limit 5 %); VE‑1 reproduced (240 el/273 nodes, 20.00 kip, 10.02/9.98 kip, 185.5 vs 185.2 plf, 2.573 kip, 0.1668 vs 0.1669 in). Wind line loads re-derived independently and agree to 0.1 plf.
- **Design:** 4 deck types (G′ ×1.15 in Z22 only), 12 chord/collector lines (C‑E2 PL12x1 for stiffness, rest PL3x3/8), 139 E1 embeds, 8 T1 tie-downs, 39 600 sf deck.
- **Checks:** drift 0.336 in X / 0.515 in Y vs 0.55 in; pier drift 0.040 vs 0.84 in; max unit shear 614.5 plf (worst zone utilisation 91 %); base connection max 96 % (E201); embeds max 92 %; chord utilisation ≤ 0.47.
- **Installed cost $208 079.73** — 67 % of the Owner's $310 000 cap (reduced from an initial $226 972 by a full-move-set search over deck palette and chord sections).