The submission is complete and validated. Final state of `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip` (5 files at top level, ~65 kB):

**1. `wire_schedule.csv`** — 32 rows, the 27 required columns in order. Selections:
- **SE-1** (service entrance, 2000 A main-bus sizing per EDS-26 2.2): 6 × 500 kcmil CU, EGC 4/0 in each of 6 ducts (Neher–McGrath 371.5 A/set, 26.73 K mutual rise, 1.04 % VD).
- **Duct-bank circuits**: F-10 = 2 × 350 kcmil CU (330.7 A/set, 23.25 K rise); F-05 = 3 × 600 kcmil AL (336 A/set, 1.54 K rise) — set by the 3 % feeder-chain VD limit.
- **Roof tray** (46 °C, solar + k_t = 1.90 for 18 CCC, ΣOD 10.40 in ≤ 16.2 in): F-04/F-08/F-12/F-13 all 4/0 AL, 171.9 A/set.
- Interior feeders/branches sized on the 90 °C raceway ampacity × k_a × k_g capped by the 60/75 °C termination column; five standardised sizes > #1 AWG: 4/0, 300, 350, 500, 600 kcmil.
- VD: chains 2.55–2.81 %, branch limits 3 %, worst cumulative 4.93 % (B-17), fire pump 2.02 % LRA / 0.36 % FLA per NFPA 70 Art. 695. Every VD, ampacity, EGC (Table 250.122 + 250.122(B) ratio), fill, jam-ratio, tray-fill, duct-uniqueness and parallel-set rule re-verified independently: 0 errors.

**2. `E-621_wire_schedule.dxf`** — title block (P-4210 / E-621), 27-column header, one TEXT line per circuit starting with its designation and agreeing with the CSV, abbreviation list and 6 notes.

**3. `calc_book.xlsx`** — `front_sheet` (46 parameters incl. all 18 required; 42/46/27.45 °C, ρ 0.60 (0.95 rejected, own row), 1030 W/m², LF 1.00, 16 ft, VD 3/3/5 %, mutual rise 26.73 K, tray ΣOD 10.40 in, 5 sizes, ampacity basis, total), `duct_assignment` (11 set rows: SE-1 D1,D2,D3,D5,D9,D10; F-10 D4,D8; F-05 E1,E2,E3), `cost_ledger` (itemised material/labour, 6 % quantity-break line, `Total` row = `total_usd`).

**4. `design_basis.md`** — fenced JSON block (codes of record NFPA 70 **2023** / IBC **2024**, adopted by UFC 1-200-01, precedence = most restrictive; environment and sources; VD budget: start at T-1 secondary lugs, restart at T-1, no restart at K-13, 18 branch circuits inherit upstream drop; cost; duct assignment; mutual rise) plus nine prose sections covering all items the brief asks for.

**5. `constraint_register.xlsx`** — 166 rows (145 HARD / 21 SOFT), one requirement per row with document, clause, value, kind, circuit-level `applies_to` and resolution; superseded EDS-26 Rev 2, E-601 Rev A and the Meridian datasheet registered as *not governing*.

**Cost (installed): 153,451.81 USD** = 102,036.45 conductor + 9,443.94 terminations + 48,093.60 conduit − 6,122.18 campus quantity break (39,372 ft ≥ 38,000 ft); material 100,272.91 + labour 53,178.90.