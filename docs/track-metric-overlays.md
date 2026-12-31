# Track metrics

Metrics are optional, derived or recorded evidence, not required for spatial validity. Current export `export_temporal_geojson` provides nonpersistent per-original-edge speed/pace display (temporal-overlay/0.1.1). It is not observed instantaneous velocity, observed crossing time or a training-performance assessment.

## Metric contract

- Keep device-recorded telemetry separate from derived metrics. Device speed and distance/time-derived speed are distinct.
- Preserve timestamp-free, spatially valid tracks. Do not infer missing timestamps, elevation, heart rate, cadence or power.
- Compute interval distance and duration only on admitted ordered original parent observations. No metrics across excluded edges, continuity breaks, missing or non-increasing timestamps.
- Preserve exact parent-edge screening status and reasons: passed, indeterminate, unavailable, not_screened. Proportional clip time is derived and must be labeled as such. A clipped interval's derived speed may exceed its parent-edge cap; do not claim it was screened independently.
- No implicit human-speed cap or smoothing of unavailable evidence. Any future smoothing or metric aggregation must retain method, version, parameters, input track revision, original parent intervals and quality state.
- Apply the same rules to full-track and TargetSegment views. Use verified lineage; repeated visits are distinct.

## Research extensions

Only derive elevation/grade, vertical speed, heart rate, cadence, effort context or repeated-passage statistics when actual supported source telemetry and segment lineage permit it. Report sample counts, missing fields and uncertainty separately. Metric overlays alone do not determine training suitability.

Verification fixtures in `tests/fixtures/metrics/` cover constant and varying speed, pause, GPS jump, continuity break and missing timestamps. Maintain source/quality/spatial and temporal-output independent regressions; absence of timestamps does not invalidate spatial tracks.
