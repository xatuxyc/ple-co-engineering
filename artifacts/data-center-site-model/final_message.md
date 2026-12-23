The deliverable is complete, re-parsed and re-verified end to end.

## Deliverable

**`/app/files/frontier__DCBim__p6_002/submission/model.ifc`** — IFC4 STEP (10,161 bytes, ~159 entities, single `IfcProject` → single `IfcSite` → 7 `IfcBuilding`s with real `IfcBuildingStorey` entities, `Body/SweptSolid` extruded footprints, `DCD_Layout` psets, and the `DCD_Networks` JSON pset on the site; no `BoundingBox` representations).

## Design

| id | type | ph | footprint (m) | area m² | H | storeys | GFA |
|---|---|---|---|---|---|---|---|
| DH_P1 | data_hall | 1 | (127,196)–(232,240) | 4620 | 9.0 | 2 | 9240 |
| DH_P2 | data_hall | 2 | (20,196)–(125,240) | 4620 | 9.0 | 2 | 9240 |
| CTP | cooling_plant | 1 | (195,241)–(240,260) | 855 | 8.0 | 1 | 855 |
| GEN | generator_yard | 1 | (272,239)–(298,260) | 546 | 5.0 | 1 | 546 |
| SUB | substation | 1 | (206,171)–(290,186) | 1260 | 8.0 | 1 | 1260 |
| BRM | berm | 1 | (252,216)–(296,232) | 704 | 12.0 | 1 | — |
| RET | stormwater_retention | 1 | (20,20)–(90,55) | 2450 | z −0.3→0 | 1 | — |

Entrance at (176,0) on the sole permitted south frontage; a single continuous 5 m road network (trunk up the upland corridor at x=176, east spine y=192, north leg to the CTP/GEN yard) serves every building within 18 m. MV runs POI (320,195) → bus at SUB → DH_P1 and (phase 2) → DH_P2, entirely clear of wetlands but allowed to cross if needed.

## Key results (all 17 binding requirements verified locally, no oracle)

- **Objective: 1.0×279.2 MV + 0.3×374.0 road = 391.4** (cap 473, reference 454.7); phase-1 only **240.8** (cap 314).
- Noise: R1 **37.17**, R2 **36.89** dB(A) (limit 42.35); phase-1 alone 36.45 / 36.65. GEN (and CTP) sight lines from both receptors blocked in 3-D by DH_P1 / SUB / BRM → 10 dB insertion loss; checked robust to receiver height 1.5–2.0 m and +3 m source height.
- Aggregate footprint 11,901 m² = 13.3 % ≤ 15.1 % (13,529.6). Retention 2,450 m² ≥ 11.8 % of impervious (needs 1,625 full / 1,079.8 phase 1).
- 18 m setbacks, 8 m wetland buffer for structures, no roadway in either wetland (trunk is 16 m / 24 m clear), GEN ≥ 32 m from nearest occupied structure (≥ 28 m required), GFA ≥ 7200 per hall, heights ≤ 13.8 m, floor-to-floor 4.5 m, aspect ratios ≤ 2.5, all programme minimum areas and phase-1-only scope satisfied, graph edges typed with `via` matching drawn polylines and MV ≥ straight-line distance POI→SUB→halls.
- Local gate simulation (parse, extraction, semantics, schema, geometry, scene extent 278×240 ≤ 5× parcel) passes with 0 issues → expected verdict FEASIBLE (score 1.0).