The deliverable is finished and verified.

## Deliverable

`/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip` — 5 files, no enclosing folder (all also in `output/`):
`design_record.json`, `diaphragm_plan.dxf`, `seismic_calculations.xlsx`, `constraint_register.xlsx`, `design_basis.md`.

## Design delivered (LRFD package)

| item | value |
|---|---|
| SFRS | **intermediate precast concrete shear walls**, R = 4.0, Ω₀ = 2.5 (2.0 for collectors, UFC Table 3‑1 fn b), Cd = 4.0, hn = 31 ft ≤ 40 ft (RC III, Ie = 1.25, Site D, SDS 0.44 / SD1 0.24, SDC D) |
| seismic | Ta = 0.2628 s, Cs = 0.1375; W = 1446.8 k (E‑W) / 1652.7 k (N‑S); Fpx = 198.9 / 227.2 kip; w_px = 1105 / 947 plf; ka = 2.8 (S,N) / 3.4 (W,E); Fp = 1057 / 1284 plf; w_trib = 1716 plf (parapet lever) |
| deck | Z1 P4 · Z2 P3 · Z3 P3 · Z4 P4 · Z5 P4 · Z6 P4 · Z7 P2 · Z8 P4 · Z9 P4 · Z10 P4 · Z11 P2 · Z12 P4 — worst zone 771 plf vs φSn 852 (util 0.91) |
| chords/collectors | C1 (L4×4×3/8) on all 20 lines: 4 edge chords, 8 opening chords, 8 drag struts; chord demand 49.2 kip at the RO‑1 section (util 0.84), collectors × Ω₀ = 2.0 |
| walls | 1 × JC1 per joint (φVn 18.0 kip, demand ≤ 5.8), BA2 tie‑down every panel (φTn 66.0 kip, demand ≤ 51.0), WA2 @ 10 ft (φRn 13.95 kip, demand 10.57 / 12.84) |
| checks | envelope deflection Cdδ/Ie = **3.85 in ≤ 4.0 in** (governed by erection case S12), drift 3.85 ≤ 6.72 in, subdiaphragm L/d = 1.0 ≤ 2.5, all 12 cases S01–S12 + 100/30 + future mass + erection covered |
| installed cost | **USD 352,598** (deck 68,613 · members 23,712 · connectors 25,025 · tie‑downs 72,800 · anchors 14,448 · SFRS premium 148,000) — 10.7 % under the USD 395,000 capital cap |

## Package content
- **design_record.json** — exact template keys, as-built piers, deck zones, collector lines, wall lines, erection bracing, 12 resolved conflicts, reported quantities consistent with the analysis.
- **diaphragm_plan.dxf** — two plan views (E‑W and N‑S loading) on the required layers: w_px, per‑zone unit shear + pattern, F_x on all four wall lines (direction envelope + 12‑case envelope), chord/collector runs with axial forces, zone boundaries, grid, border, revision block, “LRFD” statement and wall‑line design summary; zero text overlaps, audit clean.
- **seismic_calculations.xlsx** — WEIGHTS, BASE_SHEAR, DIAPHRAGM_FORCES, WALL_FORCES, PARAPET_ANCHORAGE, CHORD_FORCES.
- **constraint_register.xlsx** — 87 rows (73 hard) citing SDC‑02 Rev 2, UFC 3‑301‑01, ASCE 7‑22, ACI 318‑19, DAP‑2, BDS‑2026‑DT, RPC‑CAT‑2026, 29 CFR 1926.704, ERC‑07, CDDC‑SV ‑041, GEO‑2026‑071, RFI‑041, PCS‑014, M‑601 Rev 3, A‑101 Rev 3, OBD‑CDDC‑B, PROC‑114, T‑2026‑118 (superseded/other‑building documents deliberately not cited as requirements).
- **design_basis.md** — seismic basis, cost‑efficient SFRS selection (ordinary not permitted, special over the cap), all document conflicts and the reading taken, governing check per wall line, rejected alternatives, and cost against budget.