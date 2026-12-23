The submission is complete and verified. Final summary:

## Deliverable
`/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip` (48 KB, exactly six files at the archive root, all re-verified against an independent re-derivation: 0 failures).

1. **`foundation_geometry.json`** — 6 pads × 6 foundations, Ret=2 BIM standard shape: 42 in bearing depth in Stratum I at every pad, no nulls, 3-in dimensioning grid, W1 strip footings with `sliding_fs`, `eccentricity_in`, `uplift_fs`.
2. **`ground_improvement_plan.json`** — n_s = 10, 30-in piers, **2 rigs** (RIG-1: CR-P1, CR-P2; RIG-2: CR-P4, CR-P6), mobilisation **$80,000**, 1 modulus test per improved pad, k_g 165/140/195/155 pci, treatment depth 8–10 ft, 2,206 total pier LF.
3. **`foundation_schedule.xlsx`** — owner template, 19 columns × 36 rows, agrees with the parameter file.
4. **`foundation_feasibility_matrix.md`** — per pad/per foundation demand, three-method bearing check, layered-elastic settlement, W1 sliding/overturning/uplift, governing constraint, and both alternative costs.
5. **`constraint_register.xlsx`** — 98 rows (94 live requirements first, 4 set-aside rows last), real documents and clause/table/equation numbers.
6. **`design_basis.md`** — opens with the required fenced JSON block, then the six narrative sections.

## Key results
- **Frost**: 100-yr AFI 556 F-days (1981-2010 NOAA product; superseded 1951-80 = 416) → **42 in** bearing depth per AHJ Amendment 3; no dewatering anywhere.
- **Decisions**: IMPROVED_SPREAD at CR-P1, CR-P2, CR-P4, CR-P6; SPREAD at CR-P3, CR-P5; **campus total $385,080** (2 rigs, 4 modulus tests).
- **Governing constraints**: SETTLEMENT (P1, P2, P6), BEARING (P3, P5), ANGULAR_DISTORTION (P4).
- **Limits**: max settlement 0.958 in (< 1.0 in), max angular distortion 1/553 (< 1/500), FS 3.5/3.0/2.5 per EM 1110-1-1905 Table 1-2, top-of-pier stress ≤ 17,433 psf (< 18,000), R_a 0.344–0.393 (≥ 0.33), shear-wall FS_sliding 2.30, e = 6.40 in < B/6, FS_uplift ≥ 2.97, ρ = 0.00306 everywhere (EM 1110-2-2104 §2.9.1 minimum governs), f'c/w/cm from the governing exposure class per pad.