# Research plan

Goal: identify and combine evidence-backed personal trail-running segments. Deliver useful local results before extending infrastructure.

Architecture: private activity list and FIT/GPX → single-track evidence core → private segment/route tables and maps.

| Step | Deliverable | Required checks |
|---|---|---|
| 1 · Inventory | Reconcile the activity list with local archives; identify available years, missing sources and a representative pilot. The file inventory command exists; personal data coverage is not verified. | Distinguish file duplicates, activities and passes; record parse/quality status and GPS, time, elevation, heart-rate and cadence coverage (unknown when unsupported). Screen actual area intersection; preserve nearby connections and partial records. |
| 2 · Segment atlas | Reconstruct a familiar subregion before wider coverage. Produce directed segment records, coordinates, distance, ascent/descent, signed grade profile, dates/passage counts and source intervals. | Inspect offset, parallel paths, crossings, gaps, opposite/repeated passes, elevation noise and missing values. Surface, technical difficulty, current access and safety need separate evidence. |
| 3 · Training routes | Compare valid repeated passes and produce 2–3 practical routes for contrasting goals: sustained climbs, repeats, mountain endurance or descent practice. | Trace metrics; report sample sizes, effort/fatigue context and uncertainty. Check connectivity, direction, distance/gain/time, repetition and export; field-check novel combinations. |
| 4 · Race comparison and updates | Compare verified routes to target race terrain and refresh from new activities after the pilot is useful. | Compare climb length/grade, ascent density, descents, transitions and fatigue; report mismatches; reimport idempotently, preserve originals and versions, recompute affected results. |

Only step 1's local file-listing entry point is implemented. Do not claim real activity coverage, completed segments or training routes until evidence is processed and checked.

Reuse the [existing evidence core](docs/v0.1-support-boundaries.md); before larger batches, evaluate sparse/timer handling, strict JSON admission and resource limits against the actual workload. Preserve independent verification, regression coverage and immutable source lineage. No inferred paths, missing telemetry, or observed boundary timestamps. Keep private data outside Git. Do not build standalone services, databases, generalized adapters, UI or skill packaging until a concrete research need establishes their value.
