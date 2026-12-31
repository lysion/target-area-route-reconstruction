# Research roadmap

Goal: identify evidence-backed local trail-running segments and combinations for specific training objectives. Deliver useful results on real private data before generalizing infrastructure.

## Architecture

`Private FIT/GPX and activity list → existing single-track evidence core → private segment/route tables and maps`

Reuse the existing core as a library; keep research steps as small local scripts until a repeated need justifies an abstraction. The first output can be ordinary tables and maps. No new service, database, generalized adapter, persistence layer, agent packaging or UI is required.

## Delivery plan

| Priority | Deliverable | Verification before proceeding |
|---|---|---|
| 1 · P0 Inventory | File inventory, then reconcile historical activity list and select pilot tracks. Local byte inventory command implemented; actual archive coverage and telemetry unverified. | Distinguish files, activities and repeated passages; report available periods, missing sources, parse/quality status and GPS, time, elevation, heart-rate and cadence coverage (unknown when unsupported). Screen actual region intersection later, preserving useful connections and partial records. |
| 2 · P1–P2 Network / terrain | Pilot map and directed segment table for one familiar training subregion, then extend to the wider area. Include evidence source, dates/passage count, distance, grade profile, signed elevation and ascent/descent. | Inspect GPS offsets, crossings, parallel paths, gaps, repeated and reverse passages; require observed topology and direction; test elevation noise and missing values. Surface, technical difficulty, safety and access require additional evidence. |
| 3 · P3–P4 Training selection / combinations | Passage comparison and a first set of 2–3 practical routes for contrasting objectives (e.g. sustained climb, hill repeats, mountain endurance or descent practice). | Trace metrics to valid telemetry; record distinct dates, effort/fatigue context, dispersion, sample counts and unknowns. Use explicit suitability criteria, not fastest speed alone. Check route connectivity, direction, time/distance/gain, repeats and exports; field-check novel combinations and access before navigation. |
| 4 · P5–P6 Race matching / updates | Compare verified local routes against target race profiles; refresh the evidence when new activities arrive. Start only after useful pilot routes exist. | Compare climb length/grade, ascent density, descents, transitions and preceding fatigue; report mismatches. Reimport idempotently, preserve originals and versions, recompute affected results and invalidate unsupported recommendations. |

P0 step 1 is file-level only: no activity count, parsed coverage, network or region classification can be inferred from hashes. Reuse private archives first; acquire additional source bytes only with authorization. Keep external runs/races available for comparison and do not silently fill map-only connectors.

## Retained core and acceptance limits

- M0–M2: accepted (M2 PASS_WITH_LIMITATIONS). Preserve frozen contracts, schemas, tests, independent verifiers and raw/quality boundaries. Existing support is documented in [core support boundaries](docs/v0.1-support-boundaries.md).
- M3: parked, unmerged [draft #36](https://github.com/lysion/target-area-route-reconstruction/pull/36), exact archive head [028f867](https://github.com/lysion/target-area-route-reconstruction/tree/028f8678501f3fd1a08157004046696712697a18). Normal CI passed; F6 scaling and final-source 1,600-part task-time gates failed. Do not merge wholesale or declare M3 accepted.
- Before multi-track processing, assess F3 timer/sparse observations, F5 strict JSON and F6 resource limits on the actual workload; selectively extract necessary verified fixes. Small sequential pilots are not F6 certification or trusted persistent reload.
- No inferred missing paths, metrics or observed boundary timestamps. All results must be reproducible from stated input, settings and evidence. Keep direction, source interval lineage and uncertainty. No private records or generated personal routes in Git.

Historical references: [former M0–M9 roadmap](https://github.com/lysion/target-area-route-reconstruction/blob/94c43b76c23eaa24da5a0ff560abfc69fe890072/ROADMAP.md), [M3 custody contract](https://github.com/lysion/target-area-route-reconstruction/blob/26f15cc2c494543c44c4d11ae4d92ba7e6f2f09a/docs/milestone3-evidence-custody-contract.md), [F3–F6 requirements](https://github.com/lysion/target-area-route-reconstruction/blob/26f15cc2c494543c44c4d11ae4d92ba7e6f2f09a/docs/post-m2-f3-f6-action-plan.md).
