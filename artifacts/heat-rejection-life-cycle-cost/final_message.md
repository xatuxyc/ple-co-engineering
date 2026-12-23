The deliverable is complete, validated, and current on disk.

## Deliverable

`/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip` (8 files, zip integrity verified, read back and re-parsed independently):

| file | content |
|---|---|
| `CT_SCHEDULE_{CUP,ANNEX,LAB}.dxf` | `M-CTWR-SCHD` `<TAG> <KEY> <VALUE>` rows (11 per cell + 14 `PLANT` keys), one closed `M-CTWR-PLAN` LWPOLYLINE per installed cell in M‑401 Rev C feet coordinates, `G-TBLK` with revision |
| `CT_CALC_{CUP,ANNEX,LAB}.xlsx` | `DesignPoint`, `OffDesign` (180 bins, 8760 h, all columns numeric), `WaterBalance`, `Energy`, `LifeCycleCost` |
| `constraint_register.csv` | 150 rows, `document` column cites only adopted documents (DC‑02, EC‑01, UFC 3‑410‑01, PBS‑P100, UFM 3‑230‑13, 10 CFR 431/436, NISTIR 85‑3273‑40, PW‑LTR‑014/019, UT‑01, WT‑01, VD‑01…05, 23 65 00, M‑401 Rev C, S‑401, E‑501/E‑601, M‑601, M‑603, RFI‑031/034) |
| `design_basis.md` | prose + the three `CONFLICT` lines and three `GOVERNING CONSTRAINT` lines in the prescribed form |

## Selected plants (LCC‑net‑savings optimum, LOSS‑FACTOR declared)

| | CUP | ANNEX | LAB |
|---|---|---|---|
| cells / model | 4 × CTX‑0600‑S | 4 × CTX‑0900‑S | 3 × CTX‑0900‑S |
| flow / wfrr | 1800 gpm / 0.75 | 2810 gpm / 0.781 | 2025 gpm / 0.75 |
| achieved CWS / CWR / range / approach | 85.36 / 98.02 / 12.66 / 5.36 | 84.25 / 93.00 / 8.75 / 4.25 | 85.99 / 100.58 / 14.60 / 5.99 |
| reset floor / offset, COC | 60 / 8.5, 4.14 | 75 / 7.5, 4.71 | 55 / 6.5, 3.87 |
| annual makeup vs allocation (kgal) | 8 358 / 10 300 | 12 600 / 12 600 | 14 488 / 17 400 |
| peak demand vs MCC spare (kW) | 488.1 / 528 | 564.4 / 590 | 610.0 / 641.14 |
| LCC / basic LCC / net savings ($) | 5 459 708 / 5 709 397 / **+249 689** | 7 851 816 / 7 695 520 / **−156 297** | 7 297 555 / 7 837 001 / **+539 446** |

Governing constraints: CUP structural capacity (0.0250), ANNEX water allocation (0.0000), LAB electrical capacity (0.0485). Conflicts resolved: UFC 3‑410‑01 2‑4.2.4 over PBS‑P100 5.3.1 (design WB 80 °F = 1 % WB + 5 °F; PBS‑P100 0.4 % basis kept only for the 81 °F redundancy case), UFM 3‑230‑13 (5 Feb 2026) over UFC 3‑230‑13 2023, M‑401 Rev C over Rev B.