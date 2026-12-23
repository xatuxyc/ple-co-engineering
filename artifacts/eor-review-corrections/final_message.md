The submission is complete and verified. Final state:

**`/filesystem/dc_structural__eor_revision__blind/output/submission.zip`** (31 KB, 7 files at top level, 65 KB uncompressed):

| File | Content |
|---|---|
| `disposition_register.csv` | 34 EOR comments (BP-2 + BP-3): 24 incorporated, 2 documented non-concurrences (EOR-2-011, EOR-3-030), 8 void (author not on roster ×2, no timestamp ×2, markup only on a superseded print ×2, closed-elevated in the 60 % review ×2) |
| `sheet_index.csv` | 56 sheets regenerated in A/E/C CAD Standard Table 2-3/2-4 order (the export's alphabetical sort discarded) |
| `revision_log.csv` | 33 sheets: BP-2 amendment mark 3, row 9 on the six full blocks, MMM YYYY date; BP-3 rows state that no revision entry is made |
| `issue_plan.csv` | BP-2: 3 bundles (48.6/32.6/38.3 MB); BP-3: 2 bundles (47.4/43.8 MB), discipline sets intact, all ≤ 50 MB |
| `continuation_sheet.md` | BP-2 Amendment 0003 continuation sheet in the FC 1-300-09N Figure 18-1 form incl. **DOCUMENT 00 01 15 LIST OF DRAWINGS** and the drawing-index listing; BP-3 gets the short "not a change to a solicitation" statement |
| `constraint_register.xlsx` | 77 requirements (65 hard) with real document, clause, value, binding items |
| `design_basis.md` | one fenced JSON block + narrative (layer conflict, BP-3 window, BP-2 overflow) |

**Key results**
- **BP-2 → AMENDMENT 0003** (already advertised 6 Jul 2026, bid opening 28 Sep 2026): overflow **Option 2**, 1,760 USD (8-row capacity; six blocks full, option 1 = 3,120 USD; option applied set-wide because 7.3 forbids a per-sheet mixture that would have cost 1,040 USD). Ledger: 14,400 + 16,100 + 12,800 + 4,327.15 + 3,360 + 1,760 + 2,400 + 0 = **55,147.15 USD**; 14 production days, finish 14 Sep, D = 0; backcheck window 15 days (6.e(4), solicitation already advertised).
- **BP-3 → PRE_ADVERTISEMENT_REISSUE** (advertisement 9 Nov 2026 per the later CO memorandum; bid opening 12 Nov): no change number, no revision marks, no overflow. Ledger: 9,600 + 17,250 + 12,800 + 4,508.24 + 0 + 0 + 2,400 + 0 = **46,558.24 USD**; 12 production days, finish 12 Sep, D = 0; **backcheck window 30 days** (ER 415-1-11 6.g, counted back to 10 Oct 2026 — the amendment course would have pushed bid opening to 24 Nov, D = 12, 51,360 USD).
- **Layers used:** `G-ANNO-REVC` / `G-ANNO-REVS` (A/E/C CAD Standard R6.2, App. A), precedence fixed by FC 1-300-09N 12-3.3.4; the Z-ANNO pair in 12-3.6.1 is record-drawing only, and CAD R6.0 is superseded by R6.2.
- **Title-block defects (re-issued sheets):** BP-2 S-301 `CHK_EQUALS_DRW`, BP-2 E-501 `SEAL_DISCIPLINE_MISMATCH`, BP-3 A-501 `CHK_EQUALS_DES`, BP-3 M-101 `SEAL_DISCIPLINE_MISMATCH`.
- **Added sheets:** S-201A, M-502A (BP-2); A-401A, M-501A (BP-3) — supplemental designators per CAD Std 2.4.4.1, sheet-type digits matched to their callout indicators.
- Licensing check (16-word verbatim runs) and clause-existence checks were run on every deliverable: zero hits.