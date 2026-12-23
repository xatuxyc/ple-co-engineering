The submission is complete and on disk.

## Deliverable

`/filesystem/field_eng__constructability_4d__blind/output/submission.zip` (6 files, verified archive, contents identical to the loose files beside it):

| file | content |
|---|---|
| `construction_sequence.csv` | all **294 issued activities** (42 zone-lifts × 7 types), issued `activity_id`, issued durations, `finish = start + duration`, whole days from 0, every issued predecessor respected, 7 gangs `G1–G7` (interval-coloured, no double-booking), issued crane hours, workspace volumes from the zone hollow + scaffold face |
| `stability_check.csv` | **42 rows**, one per zone-lift, keyed level+zone, `temporary_bracing`, demand = max(12 psf × exposed area, 2 % of shoring design load × area), capacity = braced bays × 4000 lb, verdict `pass` |
| `occupancy_report.csv` | **42 rows**, occupied/shored windows, crane-hour totals and laydown units recomputed from my own sequence |
| `temporary_works.json` | designer, drawing reference, and per zone-lift `shoring / reshore / scaffold / bracing / crane` with every field the verifier reads |
| `constraint_register.csv` | **154 rows** — every one of the 31 TWP-09 rev C parameters plus clause-by-clause TWP-09 and the five adopted CFR documents, catalogue capacities/costs; no citation to rev B, to MS-14 or to any clause outside the shipped text |
| `method_note.md` | 1810 words: governing document (rev C over rev B; issued activity list over the rev A baseline; schedules over IFC), the early-strike + reshoring method, the constraint governing each zone, margins, and the LivingBIM / DOI 10.5281/zenodo.17934615 / CC BY 4.0 attribution |

## Key results

- **Programme**: last activity finishes **day 208** of the 250-day date; mean zone-lift price **940 units** (temporary works 22 395 + 4 units/day).
- **Peaks vs limits**: gangs 7/8, crane **9.56/10 h**, yard soffit **3499/3600 sf**, scaffold face 111.1/120 ft, laydown 12/16 units, stair-core zones shored 1/1 — every site-wide cap held with margin, and completion is 42 days early.
- **Design**: SP-16 posts (3.5 ft grid where 387.6/397.6 psf, 4.0 ft where 372.6 psf, all ≤ 6000 lb), full reshoring RS-16 @ 8 ft until 28-day age, SF-3/SF-5 scaffolds at light/medium/heavy duty with 4× plank capacity (19/28.5/47.5 in platforms), 42 in guardrails, 12 in front-edge gap, mud sills at ≤ 1374 psf against 2000 psf, XB-1 bracing sized on the notional 2 % demand (5792–9512 lb), crane on **CP-C** with Option (3) demarcation at 140 ft ≤ 155 − 10 ft.
- **Self check**: an independent re-simulation of the declared package against the corpus (`work/verify.py`) reports **0 errors**.