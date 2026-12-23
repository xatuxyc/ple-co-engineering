The study package is complete and verified on disk.

## Deliverable
`/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip` (3 files at the zip root):
- `conveyance_study.xlsx` — all 11 template sheets, headers row 1 exactly as the template
- `conveyance_study_report.md` and `conveyance_study_report.pdf` (17 pages) — same content in Markdown and PDF

## Workbook contents
Items 7 · Segments 38 · Structures 23 · Pulls 25 · Alternatives 34 · Takeoff 1,195 priced lines · LaborRates 9 crews · EquipmentRates 10 · Markups 9 · Register 51 requirements · Findings 12.
Alternatives K–U (`direct_cost_usd` … `cost_per_lf_usd`) are live formulas over G–J, the length and `Markups!$B$2..$B$9`; LaborRates `loaded_rate_usd` = `=D*(1+F/100)+E`. I re-evaluated every formula with an independent evaluator: the chain reproduces the Items totals to the cent.

## Recommendations (design current from the Rev D settings schedule)
| Item | Type | Cable | Sets | A/set | Route ft | Total project cost | $/LF |
|---|---|---|---|---|---|---|---|
| C01 | CEDB | 500 kcmil | 2 | 331.5 | 930 | 328,496 | 353.22 |
| C02 | CEDB | 500 | 2 | 331.5 | 1,210 | 431,671 | 356.75 |
| C03 | CEDB | 350 | 1 | 410.1 | 550 | 142,305 | 258.74 |
| C04 | CEDB | 250 | 1 | 330.5 | 1,315 | 333,688 | 253.76 |
| C05 | RMC | 250 | 2 | 160.0 | 400 | 210,711 | 526.78 |
| C06 | OH (1/0 ACSR, 6 poles) | — | 1 | 196.0 | 1,967 | 197,030 | 100.17 |
| C07 | CEDB | 250 | 1 | 330.5 | 680 | 200,012 | 294.14 |

Admissibility: CEDB only for the site items (IEDS 4.2), UEDB/DBC excluded, whole-run HDD excluded (IEDS 4.3 bore limits), OH excluded inside the industrial-area polygon except C06 whose route runs outside it (IEDS 4.1); C05: RMC only (UFGS 26 20 00 3.1.6.7 / UFC 3-520-01 Table 3-1 Art. 328), EMT and both trays excluded (IEDS 5.1 headroom vs A-501 Rev 1). All types are nevertheless priced.

Mark-ups: JOOH 9.5 %, HOOH 4.5 %, profit 7.949418 % (UFC 3-740-05 weighted guidelines), bond 1.2219 % (surety schedule on the recommended programme, 15 months), escalation 1.0193876 (UFS 3-701-01 Table 4-2), contingency 5 %, SIOH 5.7 %, area cost factor 1.000, WD CA20260022 Mod 5.

## Self-checks run
Route/pavement/cover compliance (24 in under CUP-1 pavement, 120 in bores, no open cuts), utility separations (9 crossings, ≥12 in), tree TPZ clearances, duct fill ≤ 40 %, jam ratio outside 2.8–3.2, every pull below 6,000 lb tension and 600 lb/ft sidewall, segment/pull/geometry consistency, formula evaluation, and template header equality — all clean (only expected: the C06 overhead span is not a cable pull).

Findings reported include the superseded Rev C settings and Mod 2 wage determination, the withdrawn Amendment 0001 timing/JOOH, SWBP 1,000 vs 600 lb/ft, EP fuel vs job invoice, GEO Table 2 soil type vs logs, C-101 missing T-208, W-12 record 72 in vs SUE 56 in, E-001 560 A vs Rev D 640 A, and the Government Estimate Template's 1.16 area cost factor (UFS 3-701-01 4-1.1 prohibits it on a detailed take-off, so 1.000 was used).