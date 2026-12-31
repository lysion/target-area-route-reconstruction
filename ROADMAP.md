# Training-network research roadmap

Objective: identify personally useful trail-running segments and combine them into repeatable training routes using actual historical activity evidence. The accepted spatial pipeline is the foundation, not the research endpoint.

## Status

| Work | State |
|---|---|
| M0–M1 domain and fixture contracts | DONE (historical) |
| M2 local single-activity FIT/GPX pipeline | DONE — PASS_WITH_LIMITATIONS |
| M3 persistence/resource-control stack | PARKED — unmerged; F6 acceptance open |
| P0 historical evidence inventory | NEXT — coverage unverified |
| P1–P6 training research | NOT STARTED |

[M3 draft #36](https://github.com/lysion/target-area-route-reconstruction/pull/36) preserves all 15 commits from former PRs #24–#35 at exact head [028f867](https://github.com/lysion/target-area-route-reconstruction/tree/028f8678501f3fd1a08157004046696712697a18). Normal CI passed on that head, but formal F6 scaling and final-source 1,600-part task-time gates failed. Do not merge the entire stack as a shortcut; extract necessary verified correctness/resource improvements individually when justified. No M3 exit/release claim.

## P0 — Inventory historical evidence

- Enumerate all available trail runs and ordinary runs with possible mountain segments; record period, platform and source availability. Reuse private local/synced FIT/GPX archives first; acquire additional bytes only with authorization.
- Screen by observed intersection with the selected training area and nearby useful connections. Preserve partial/unknown tracks; do not cut useful routes at administrative boundaries. Keep race/external regions separate for comparison.
- Produce a private activity manifest: stable activity/source references, type, time, checksum when available, source/parse/quality status, GPS, elevation, time, heart-rate and cadence coverage, and deduplication status. Distinguish activities, sources and repeated traversals.
- Exit: counts and periods reconcile with available source lists; missing/unusable evidence and representative sample selection are explicit. No claim of complete data acquisition without proof.

## P1 — Reconstruct the personal training network

- Reuse the accepted normalization and quality/spatial pipeline in bounded reproducible batches. Calibrate matching and splitting against representative tracks before fixing thresholds.
- Identify overlapping traversals and supported junctions: retain direction, occurrence and source interval lineage. Do not connect mere crossings, parallel paths, missing or excluded intervals, or unobserved gaps.
- Output private versioned nodes/edges, direction-specific traversal counts, evidence quality, source lineage and adjacency.
- Exit: tests and private review cover GPS offset, duplicates, opposite directions, repeated passes, intersections without connectivity and gaps; every admitted edge traces to evidence; identical input/policy regenerates identical output.

## P2 — Segment and measure terrain

- Define interpretable training segments by grade changes, continuous length, topology and documented terrain. Compute distance, signed elevation change, ascent/descent, grade profile and continuity by direction; retain elevation source and versioned filtering.
- Allow multiple labels: sustained climb, hill repeats, steep uphill hiking, runnable gradual slope, technical descent, fast descent, rolling endurance, easy mountain endurance, and climbs after accumulated effort.
- GPS/grade alone cannot establish surface, technical difficulty, safety or access. Record direct evidence or field-verification status, otherwise unknown.
- Exit: inspect representative segments against source/elevation evidence; verify direction reversal, noise, clipping and missing-elevation behavior.

## P3 — Evaluate individual traversal performance and training value

- For each directional passage, calculate elapsed/moving time, pace, vertical speed, heart rate, cadence and preceding effort only where valid source telemetry permits. Label estimation methods; never fabricate missing metrics or observed boundary timestamps.
- Retain valid sample counts, distinct dates/activities, recency, robust central values, dispersion and contextual differences. Compare similar direction, effort, preceding fatigue and conditions; flag exclusions and uncertainty.
- Rank by explicit objective-specific terrain suitability, personal performance evidence and accessibility, not maximum speed or slope alone.
- Exit: repeat-pass comparisons trace to original passages; missing/noisy telemetry and small samples stay explicit; ranking trade-offs are reviewable.

## P4 — Combine training routes

- Assemble direction-valid connected edges for requested available time, distance, ascent/descent, intensity, start/end, surface, repeat policy and target segment types.
- Offer mountain aerobic, climb-focused, high-climb-density, descent practice and long endurance combinations. Minimize unnecessary connector distance while respecting training objectives.
- Distinguish previously observed full routes from novel combinations of observed sections. Map-only/unverified connectors are labeled candidates, not silently used in navigation-ready routes.
- Exit: check topology, direction, gain/distance, repeat counts, unknowns and export consistency; field-check new combinations and current access before navigation.

## P5 — Match target race profiles

- Use authorized race route/profile evidence; compare climb length/grade distribution, ascent density, descent, transitions and preceding fatigue with local segments and combinations.
- Output several feasible options with matching and missing features, prerequisites and practical constraints.
- Exit: grounded comparisons and reviewable trade-offs; do not infer current course/access conditions or physiological suitability solely from geometry.

## P6 — Incremental maintenance

- Add new evidence without modifying originals; retain source/policy/network versions, changed edges and historical mappings. Recompute affected results; retries and repeated imports are idempotent.
- Exit: manifest reconciles, unaffected results reproduce, changed/obsolete evidence is traceable, and no stale unsupported route remains recommended.

## Engineering constraints

- Preserve M0–M2 contracts, schemas, tests, independent verifiers and immutable raw/quality boundaries.
- Before P1 batch use, review F3 (FIT timer/sparse observations), F5 (strict JSON) and F6 (batch/resource limits) against the actual workload; selectively extract narrow verified fixes. Bounded research is not trusted persistent reload or F6 certification.
- Defer generalized platform adapters, inferred missing paths, enhanced custody, standalone skill packaging, generic releases and elaborate visualization until a demonstrated research need. Do not change existing acceptance thresholds retrospectively.
- Keep code deterministic, algorithms/versioned settings explicit, private data outside Git and test evidence reproducible. A planned stage is not an implemented stage.

Historical engineering references (immutable commit links; not active development tasks): [prior M0–M9 roadmap](https://github.com/lysion/target-area-route-reconstruction/blob/94c43b76c23eaa24da5a0ff560abfc69fe890072/ROADMAP.md), [M2 support limits](docs/v0.1-support-boundaries.md), [M3 custody requirements](https://github.com/lysion/target-area-route-reconstruction/blob/26f15cc2c494543c44c4d11ae4d92ba7e6f2f09a/docs/milestone3-evidence-custody-contract.md), [F3–F6 action requirements](https://github.com/lysion/target-area-route-reconstruction/blob/26f15cc2c494543c44c4d11ae4d92ba7e6f2f09a/docs/post-m2-f3-f6-action-plan.md). The original sequence remains historical engineering evidence; the research sequence above governs new work.
