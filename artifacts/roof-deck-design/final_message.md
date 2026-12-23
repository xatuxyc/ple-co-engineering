The submission is complete, verified, and zipped.

## Delivered

**`/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`** (4 files at root):

| file | content |
|---|---|
| `deck_design.xlsx` | `Zones` (3 zones / 14 rectangles), `DesignBasis` (all 17 keys), `Drifts` (4 rows), `CalcSummary` (3 rows), `Diaphragm` (S05–S10), `BOM` |
| `roof_deck_plan.dxf` | 14 closed LWPOLYLINEs on `S-DECK-ZONE`, 3 zone TEXT labels on `S-DECK-TEXT`, 48 framing lines on `S-FRAMING`, 3 openings on `S-OPENING`, units = feet, grid coords |
| `constraint_register.xlsx` | `Register`, 104 rows (single document, ≤3 clauses, ≤8 numbers each) |
| `design_basis.md` | governing-document rulings, snow/seismic/wind bases, diaphragm model + classification, zoning rationale, cost reconciliation, deflection/end-reaction checks |

## Key results

- **Deck:** NORDECK B-36, 2 gages (18 ga 37,152 sf; 22 ga 5,040 sf), 2 patterns (36/9 and 36/5, SCREW-10 at 3 per span), 3 zones in 14 rectangles, 42,192 sf net of the 3 framed openings. **Installed cost 231,909 USD** (area 179,584 + fasteners 25,499 + connectors 8,087 + set-ups 18,740).
- **Basis:** pg 63 psf, Ce 0.90, Ct 1.00, Is 1.10 → pf 43.66 psf, γ 22.19 pcf, Lr 20 psf, qh 29.93 psf, a 12.8 ft, SDS 0.44, Ie 1.25, R 3.25, W 26.73 psf, Fpx 195.4 kip, wind 118/152 kip, **diaphragm semi-rigid**.
- **Drifts:** MEP-PH-1 W 104.3 psf (x 60→41.2), SCR-N S 89.5 (y 163.7→147.5), PARAPET N 34.0 (y 179.3→167.1), RTU-1 E 98.2 (x 36→53.7).
- **Lateral (in-plane model rebuilt from LAT-2026-003):** max shear 74.4 plf vs ≥569.8 plf capacity; max in-plane deflection 1.04 in ≤ 1.60 in; chord 32.8 kip ≤ 38.0 kip; amplified collector 56.5 kip ≤ 58.0 kip (the governing splice, deliberately kept below the ceiling rather than maximising G′); regularising springs carry <0.4 % of applied force.
- **Governing scenarios:** Z1 S02 (0.91), Z2 S02 (0.91), Z3 S04 (0.98); deck deflection 0.27/0.28 in ≤ 0.30 in; end reaction 1,062 lb/ft ≤ 2,310.
- Fixed during this iteration: the seismic-hazard citation now names the **ASCE 7-22 RC-III Site Class D** map (SDS 0.44/SD1 0.24) instead of the superseded 2019-preliminary ASCE 7-16 RC-II Class C run; documented that no uplift credit is taken for sidelap connectors; corrected the diaphragm-shear utilisation statement; and verified (via DP search + re-analysis) that cheaper 14-rectangle partitions all push the amplified collector above the 58.0 kip splice, so the incumbent design is retained.