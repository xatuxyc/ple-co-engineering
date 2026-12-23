The turnover package is written to `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip` (7 files, top level).

**What's in it**

| file | content |
|---|---|
| `flush_plan.csv` | 52 rows — 8 circuits × 7 stages (HYDRO only on C3, C5, C6, C7, the four whose CX‑02 charts are not on file ⇒ not accepted results under 01 91 13 cl.1.3 and owed a retest at 127.5 psig / 120 min) |
| `chemistry_plan.csv` | 40 rows — cleaner, dispersant, polysilicate ± azole, maintenance top‑up, with basis volumes, whole packages, pH bands, 14‑day hold |
| `acceptance_matrix.csv` | 96 rows — RINSE (cond 676.5 µS/cm; pH 7.5–7.9), PASSIVATION (PS ≥ 40 ppm, TTA ≥ 10 ppm, pH), DISCHARGE (pH 6.0–9.0, ≤ 104 °F), TURNOVER (PS ≥ 80 ppm, TTA ≥ 10 ppm, bacteria ≤ 1000 CFU/mL) |
| `schedule.csv` | 100 activity rows, 24 crew‑shifts, 2 crews, FS‑1200‑A not before hour 48, all TM‑1…TM‑4 met |
| `resources.json` | skid_assignment, water_profile (daily), discharge_profile, power_check, chemical_orders (lead_days / order_by_day), cost breakdown |
| `constraint_register.csv` | 122 requirements, all cited to the current project documents (23 25 16 Rev 3, 23 21 16 Rev 3, 01 91 13 Rev 2, UFC 3‑230‑13 (2023), VD‑01…06, SW‑01…04 Rev B, SI‑04/05, CX‑01/02, M‑601…603, RFI‑022/031, 29 CFR 1910.1200, 40 CFR 403) — no superseded/cancelled document cited |
| `MOP.md` | 330 lines — narrative, design basis with a `GOVERNING CONSTRAINT` line per circuit, 15 conflicts resolved, defects, 29 CFR 1910.1200 safety section |

**Key engineering numbers**
- Flush flows 230–1255 gpm at ~10 % head margin; governing velocity ≥ 3.28 / 4.0 ft/s everywhere; C8 capped at 230 gpm so ST‑601 stays inside its 25 ft w.c. max dP; C6 on the FS‑600 at 440 gpm (inside the 700 gpm curve).
- Rinse displacements n = 6 (C1, C2, C3, C8) and 8 (C4–C7) from C_n = 615 + (C₀−615)e^(−ηn) ≤ 676.5 µS/cm; one cascade chain C1→C5→C3→C4→C8→C2→C6→C7 transfers 38,266 gal, which is what keeps the effluent under the 540,000 gal authorisation.
- Chemistry: polysilicate–azole on all circuits (paragraph text of UFC 6‑2.2.5 governs Table 6‑2, cl.3.5), CL‑100 on C1–C3, CL‑210 on C4–C8 (Cu 1.6 / Zn 5.5 mg/L, both inside SW‑03 limits — CL‑100 would have forced tankering).
- Water 607,259 gal (531,071 metered + 76,188 trucked, peak day 80,915 gal ≤ 92,000), effluent 522,750 gal to sewer (margin 0.0319), no hauling.
- Total programme cost **$49,591** (crew $19,680 · skids $12,990 · water $4,801 · effluent $4,914 · chemicals $7,206), on the 23 25 16 cl.3.10 basis.
- Governing constraints: rinse endpoint (margin 0.0198) on C1–C3, rinse endpoint (0.0289) on C4–C7, authorised programme discharge volume (0.0319) on C8.