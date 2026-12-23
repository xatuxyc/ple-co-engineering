The note is written, validated and in place. Here is the summary.

## Deliverable

**`/filesystem/CFDME-2025-041_resolution_note_revA.docx`** — a 6-page Word memorandum addressed to Marguerite Falk, PE, answering peer-review checklist **item 4** from records already on the file server (no new run, no new meshing).

## Key results in the note

**Where the plume resolution index lands (fine/reporting grid — the grid behind §5.4's 1461 K / 12.4 m/s, the 84% figure, and §6.3's choice for the six SOW §3.1 cases):**
- Q̇ = 30.1 MW (30,120 kW = 10,040 kW/m × 3.0 m); **D\* = 3.74 m** (the file's 3.76 m is a 0.5% arithmetic slip from its own intermediate 27.08^(2/5)).
- **dx in the buoyancy-dominated region = 0.125 m**, not the 0.5 m background: the fire-source refinement zone carries two levels above background (§6.2), confirmed by checkMesh (min cell volume 0.001936 m³ → 0.1246 m) and by the zone volume being identical on all three grids (156,800×0.25³ = 458,080×0.175³ = 1,256,640×0.125³ ≈ 2,454 m³). The production mesh matches (0.125 m within 3.00 m of the plume source).
- **D\*/dx ≈ 30 (29.9), not 7.5** (which is 3.76/0.5 m). Band 5–10 → **not met**; the excursion is **upward** (over-resolved — compute cost, not an under-resolution finding). All three study grids sit above the band on their real plume cell size (15.0 / 21.4 / 29.9).

**What the acceptance rests on / decision needed:** §5.1 cannot be claimed, so acceptance rests on **§5.2 Pope alone — 84% vs the ≥80% minimum** (permitted, but not the "both criteria" default for life-safety/AHJ end use). The one decision for Marguerite: accept the Pope-only basis with the upward excursion recorded; otherwise the only route is a coarser plume mesh (dx ≈ 0.37–0.75 m) with new runs — and CO-002 (executed) refines further, pushing the index the other way.

**Resolved-energy figure vs the region:** taken **in** the region the index describes (plume axis, 0.75·D\* = 2.81 m above the source top, inside the 0.125 m shell, not a periphery probe) — but on 0.125 m cells while the reported dx is the 0.5 m background, so the two Appendix C figures are not a matched pair; probe coordinates and window length are also not recorded.

**Ambient values:** **not the site's** (1.204 kg/m³ / 293.15 K is the 20 °C sea-level pair vs a 35–42 °C site envelope) — but it makes no difference: at fixed pressure ρ∞T∞ = p/R, so D\* = 3.742 m at 20, 35 and 42 °C; elevation pressure would raise it ~3% (index ~30.8–31.0). The DWA-inherited ambient in the setup archive (223 K, 0.4 kg/m³ → D\* = 6.49 m, index 52) is flagged as an items 2/3/5 matter, not the D\* of record.

**Can item 4 close?** No, not on the report as it stands (§6 Verifications shows a three-grid table as verification evidence and puts D\*/dx and Pope only in Appendix C, on the wrong dx). It closes on the existing record with five desk actions: rewrite §6 in the body (Q̇, D\*, dx = 0.125 m, D\*/dx = 29.9, Pope 84% + probe and window), move the three-grid table to an appendix as a sensitivity study (no GCI), record the upward excursion and the §5.2 reliance with escalation, correct 3.76 → 3.74 m plus one sentence on the ambient check, and record the §7 confirmation with Marguerite's decision on the item.