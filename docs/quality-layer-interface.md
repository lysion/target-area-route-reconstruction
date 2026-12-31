# Normalized evidence and usable geometry

The local evidence core uses an explicit immutable supporting quality result. It does not add a core entity or change the relation, segment or completeness rules.

## Evidence remains immutable

TrackSource retains the raw bytes/stream evidence. CanonicalTrack retains normalized positioned observations, including suspicious coordinates, repeated positions and optional telemetry. Quality rejection never deletes, sorts, moves or reindexes these observations. A new normalizer result is a new CanonicalTrack revision, never an edit of the old revision.

A FIT Record lacking a valid position cannot become a positioned canonical observation. The raw Record remains in TrackSource, and the normalizer's diagnostic result must retain its source location and the surrounding canonical positions. The mixed positioned → missing → positioned fixture requires an explicit continuity decision; filtering out the missing Record is not permission to add an edge. GPX trkseg boundaries already establish separate canonical parts.

## Minimum supporting value type

Use an immutable `QualityProjection` result with these typed fields, supplied explicitly to assessment rather than hidden in entity extensions:

| Field | Required meaning |
|---|---|
| `canonical_track` | Exact parent identity and revision |
| `algorithm` | Name, version and deterministic parameters |
| `usable_intervals` | Ordered, non-overlapping same-part start/end TrackPositions into that revision |
| `excluded_intervals` | Ordered parent ranges, stable reason codes and diagnostic/source evidence references |
| `gaps` | Adjacent-part endpoint pairs or excluded same-part ranges, provenance, and unresolved constraints |
| `gap_constraints` (optional) | Independently justified admissible spatial bounds, with proof method/version/parameters and referenced evidence; absence means unbounded |

This is a result/value type, not a seventh identity-bearing entity: it owns no Activity or raw evidence and its indices are always those of its parent revision. Persistence, IDs, adapter quotas and reconciliation do not belong in this interface. Its supporting serialization and verifier do not require redesign of the six core schemas.

For identical inputs, version and parameters, every decision and interval is deterministic. A verifier must reject out-of-bounds, overlapping or cross-part usable intervals and gaps with unsupported proofs. Every original candidate edge is accounted for as usable or excluded. Zero-distance edges remain auditable observations. Rejected edges create usable-geometry breaks; adjacent retained points must never be joined across a rejection. Neither usable geometry nor TrackPosition is expressed against a compacted observation array.

TargetSegment lineage is regenerated from the original parent interval. A segment cannot span excluded geometry or a continuity break. Maximality is measured within each continuous usable interval; repeated visits remain distinct by parent position. If quality leaves no positive-length usable geometry, assessment is unavailable, never `outside`. Assessment uncertainty references the affected original ranges and quality provenance.

## Relation proof and completeness proof

Derive reliable positive-length inside and outside facts first. Both facts force `partial`, even with unresolved gaps. An unresolved gap cannot erase observed evidence. It can prevent exhaustive reconstruction.

For a gap with a verified admissible bound disjoint from TargetArea, target coverage may remain complete. For a bound entirely covered by TargetArea, relation may remain `inside` while the route through that bound is unreconstructed and coverage is incomplete. Merely observing two endpoints inside a local polygon establishes neither bound. A prose relevance statement or submitted relation is not such a proof. Any physically motivated bound must state its independent assumptions; a speed cap cannot silently be inferred from observed speed.

The existing CoverageUncertainty schema identifies affected range, relevance and provenance. It does **not** encode a mechanically verifiable spatial bound. General local-area `inside + incomplete` and target-irrelevant-gap `outside + complete` require independently verified supporting bounds.

The fixture `audit-inside_incomplete_world` is a noncircular witness: the target covers the entire canonical CRS84 domain, so a gap cannot leave it, while its exact geometry remains unknown. The fixture oracle assumes supplied observation edges are reliable and rejects multi-part completeness without proof (`COVERAGE_COMPLETENESS_UNPROVEN`). This is an oracle capability limit, not a universal domain rule.

## Verification requirements

- Reject an interior GPS jump without deleting its observations; preserve exact TrackPosition indices and record why adjacent edges are excluded.
- Reproduce the same result and diagnostic ordering for identical evidence and parameters.
- Never bridge GPX parts, a missing-position run, or excluded geometry; demonstrate this with a mutation test.
- Verify a bounded gap inside a local target yields `inside + incomplete`, and a bound disjoint from the target permits `outside + complete`.
- Reject the same assertions with missing, stale or unsupported bound evidence. Test partial evidence before declarations.
- Keep speed unavailable across missing/non-increasing timestamps or quality breaks while preserving spatial evidence.

Only the CRS84-domain constraint is currently supported. Useful local bounds require independently verified evidence before the conditional tests can be claimed as implemented. Quality and spatial algorithms are 0.1.3. See [current support boundaries](v0.1-support-boundaries.md).
