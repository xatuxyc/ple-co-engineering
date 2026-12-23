The submission is complete and validated on disk. Final summary:

## Deliverable
`/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip` (164 KB) containing:

**`specs/` — six Division 26 sections, each edited from its UFGS master** (guide text, references, PART structure, submittal classifications and notes retained; brackets, blanks, non‑Army tailoring and non‑applicable equipment resolved/deleted; literal paragraph numbering, `SECTION nn nn nn` / title / `08/26` banner, `-- End of Section --`):
- 26 05 73 POWER SYSTEM STUDIES (93 paragraphs; PART 2 `Not used.`)
- 26 20 00 INTERIOR DISTRIBUTION SYSTEM (654)
- 26 24 13 SWITCHBOARDS (372)
- 26 32 15 ENGINE-GENERATOR SET STATIONARY 15‑2500 KW, WITH AUXILIARIES (1026)
- 26 36 23 AUTOMATIC TRANSFER SWITCHES AND BY-PASS/ISOLATION SWITCH (235)
- 26 51 00 INTERIOR LIGHTING (402)

**`design_basis.xlsx`** — 7 sheets: `Sections` (6), `Feeders` (17 runs), `ShortCircuit` (11 buses), `Photometric` (36 spaces), `StepLoad` (2 steps), `Register` (82 requirements), `Findings` (22), no blank cells.

## Key results
- **Feeders:** every run re-sized to the smallest CDS‑7 copper selection meeting ampacity, 40 % fill and UFC voltage-drop limits — e.g. MSB 6 sets 4/0 in 6×4 in (1.475 % VD, 12.7 % fill), HM1 2 sets 2/0 in 2×3 in (1.238 %, 14.6 %), LP1A 2 sets 2/0 in 2×3 in (0.177 %, 12.4 %); longest cumulative path 2.714 % (< 5 %). Sizes, raceways, EGCs and routed lengths are stated in 26 20 00 ¶3.1.2.
- **Short circuit:** 17.52 kA at MSB → 18 kA switchboard; 14/18 kA panelboards and ATS ratings (10 kA minimum at 208Y/120 V), no series ratings; GFPE added on the 1250 A main.
- **Step load:** 2 steps (minimum), 177.8 kVA then 189.0 kVA starts, dips 10.22 % / 10.25 % (limit 15 %), recovery 1.42 s (limit 3 s), 115.2 kW ≤ 150 kW.
- **Photometric:** 36 spaces at the smallest quantity meeting the IES‑26 11.6 criteria with the PCB‑01 10 % margin; 9,815 W over 38,400 ft² → LPD 0.256 W/ft² (limit 0.285).
- **Findings** correct 35 % over-sized feeder selections, superseded‑transformer fault currents, a 65 kA non‑concurrence, a 1600 A frame vs 1250 A conductor conflict, under/over‑lighting, LPD 0.294→0.256, missing GFPE, missing voltage‑drop/fill criteria and NFPA 110 designation, in‑phase monitor lost to bracket resolution, missing EPA certificate submittal, non‑Army UFM 3‑560‑01 retained, hazardous‑location luminaires and Energy Star references, LE1 raceway enlarged 1.25→1.5 in, transformer efficiency to 10 CFR 431.196(a)(3), etc.