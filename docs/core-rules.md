# Core rules

Current normative rules, grouped by stable reference ID. Use the [domain model](domain-model.md) for full entity semantics, [schema conventions](schema-conventions.md) for representation, and [numerical policy](numerical-policy.md) for geometric comparison. These rules are not implementation status claims.

## ADR-0001 — CanonicalTrack continuity parts and no inferred geometry across gaps

CanonicalTrack supports one or more ordered **continuity parts**.

A continuity break means that the model has no continuous spatial observation across that interval.

No geometry is inferred between the final observation of one part and the first observation of the next.

A continuity break by itself:

- does not create a new Activity;
- does not automatically create a new CanonicalTrack;
- does not mean timer pause;
- does not assert a specific physical cause.

The chord between break endpoints is not evidence geometry.

Within one continuity part, adjacent observations may form canonical line geometry according to the accepted interpolation rule. The absence of an observation at every intermediate location does not by itself create a continuity break.

If a sampling interval is judged too sparse, too uncertain, or otherwise insufficient to support interpolation, that uncertainty must be represented before spatial assessment by splitting continuity or by an equivalent quality-controlled unresolved interval. The exact detection threshold is an implementation/quality rule and is not frozen by this ADR.

### Consequences

The deterministic core must not:

- include cross-gap chords in track length;
- intersect cross-gap chords with TargetArea;
- create TargetSegments across gaps;
- create route-network connectivity across gaps.

Continuity detection and quality thresholds remain implementation concerns and are not frozen by this ADR.

## ADR-0002 — Preserve source evidence and separate normalized observations from cleaned geometry

TrackSource and CanonicalTrack remain separate layers.

TrackSource preserves original source evidence and provenance.

CanonicalTrack preserves normalized observation evidence and parser/normalizer provenance.

Judgment-based cleaning, quality filtering, or usable geometry is derived evidence and must not erase or silently replace normalized observations.

Derived quality output must be attributable to a named algorithm/version.

### Consequences

- FIT and GPX may produce separate canonical derivations even when they belong to the same Activity.
- Canonical-source preference is policy, not Activity identity.
- A later parser version may produce a new canonical result from the same immutable TrackSource.
- A valid source position is not automatically equivalent to trusted cleaned geometry.

The supporting quality result is specified in [quality-layer-interface.md](quality-layer-interface.md).

## ADR-0003 — Versioned Polygon/MultiPolygon TargetArea contract

v0.1 TargetArea supports:

- valid Polygon;
- valid MultiPolygon;
- standard polygon holes.

The core rejects:

- Point;
- LineString;
- GeometryCollection;
- empty geometry;
- invalid/self-intersecting polygon geometry.

The core fails closed rather than silently repairing invalid target geometry.

TargetArea has version semantics. A revised boundary produces a new target version for assessment while source and canonical track evidence remain unchanged.

### Consequences

- One logical TargetArea may have multiple disconnected polygon components.
- Holes are handled by standard polygon topology and do not need a separate domain entity.
- SpatialAssessment identity includes a specific TargetArea version.
- Historical assessments remain auditable after boundary changes.

## ADR-0004 — Four-state spatial relation with evidence-aware uncertainty

SpatialAssessment retains four core relation values:

- inside
- partial
- outside
- unknown

No touching or boundary fifth state is added.

### Assessment precondition

SpatialAssessment is an algorithmic result for an assessable CanonicalTrack.

If acquisition/parsing produces no CanonicalTrack with usable positive-length route geometry, no SpatialAssessment is created. The workflow remains unresolved and must not synthesize `outside`.

The `unknown` relation is used when an assessable CanonicalTrack exists but unresolved spatial evidence can still change the track-area relation. It is not a substitute for source-acquisition or parser failure.

Relation is based on reliable positive-length coverage plus evidence sufficiency.

#### inside

Reliable usable track geometry is covered by TargetArea and no relevant unresolved uncertainty could place part of the track outside.

#### partial

Reliable positive-length geometry exists both within and outside TargetArea.

#### outside

No reliable positive-length target coverage exists, point contact alone does not count as traversal, and no relevant unresolved uncertainty could change the result.

#### unknown

Available reliable evidence is insufficient to prove inside, partial, or outside and an unresolved spatial interval could materially change the relation.

TargetArea boundary participates in positive-length coverage, but zero-length point contact alone does not create a TargetSegment.

The chord across a continuity break is never assessment evidence.

A gap affects an assessment only when it is relevant to that TargetArea.

Reliable constraints may establish that a gap is irrelevant, but this ADR does not freeze the reachability algorithm or thresholds.

### Consequences

Geometry-library predicates such as intersects, touches, crosses, or within cannot be mapped directly to domain relations.

A relation can be determined while TargetSegment extraction is still incomplete. Therefore the domain requires a separate representation of unresolved assessment/segment completeness, as specified by the schema.

## ADR-0005 — TargetSegment multiplicity, maximality, ordering, and lineage

One SpatialAssessment owns zero, one, or many TargetSegments.

A TargetSegment is one **maximal continuous positive-length portion** of a parent CanonicalTrack that is covered by the assessed TargetArea.

Multiple disjoint covered portions are separate TargetSegments even when a geometry library returns them as one MultiLineString result.

TargetSegments are ordered by their position on the parent CanonicalTrack.

Each TargetSegment must retain parent-track lineage through reproducible start and end **TrackPosition** values.

TrackPosition must be able to express a location between adjacent canonical observations, including an interpolation fraction.

The serialized TrackPosition uses `part_index`, `observation_index` and `fraction_to_next` as defined by the schema conventions.

### Consequences

- repeated target entry produces multiple ordered TargetSegments;
- MultiPolygon components do not create separate SpatialAssessment objects;
- polygon holes naturally split target coverage into separate TargetSegments;
- a single continuous fully covered track part produces a full-length TargetSegment;
- continuity breaks always separate TargetSegments because no geometry exists across them;
- TargetSegment geometry can be regenerated and audited from its parent lineage.

## ADR-0006 — Minimum spatial CanonicalTrack contract

The minimum **canonical observation** required by the v0.1 spatial core is:

- a usable spatial coordinate in the canonical spatial reference;
- deterministic order within its continuity part.

Timestamp, altitude, distance, device speed, heart rate, cadence, and other telemetry are optional capabilities. Their absence does not invalidate otherwise usable spatial reconstruction.

A source must preserve or establish observation order. An unordered set of coordinates is not a CanonicalTrack route.

For **positive-length route geometry**, a continuity part must contain enough usable ordered observations to produce valid non-zero-length line geometry. In practice this requires at least two non-coincident usable positions.

A CanonicalTrack derivation may preserve singleton or zero-length observations as evidence, but those observations alone do not provide positive-length route geometry and cannot by themselves support target traversal or TargetSegment extraction.

### Consequences

- timestamp-free GPX-like, GeoJSON LineString-like, or other ordered coordinate sources can participate in v0.1 spatial reconstruction;
- temporal metrics and speed/pace overlays are capability-gated rather than required for core spatial validity;
- parser/schema validation must distinguish observation validity from route-geometry usability;
- missing timestamps must not cause an otherwise usable spatial track to become invalid or `outside`;
- ordering is mandatory even when time is absent.

## ADR-0007 — SpatialAssessment coverage completeness

SpatialAssessment has a first-class **target-coverage completeness** dimension in addition to `relation`.

The semantic values are:

- `complete`
- `incomplete`

The schema field is `coverage_completeness`; its two states are fixed.

#### complete

Target-area reconstruction is `complete` when the available evidence contains no unresolved target-relevant uncertainty that could change the existence, number, extent, continuity, geometry, or lineage of positive-length TargetArea-covered route portions.

Completeness is target-relative. A CanonicalTrack may contain uncertainty elsewhere and still be complete for a specific TargetArea when that uncertainty cannot affect target coverage.

#### incomplete

Target-area reconstruction is `incomplete` when at least one unresolved target-relevant uncertainty could change the reconstructed TargetArea coverage, even if the core relation is already determined.

Known TargetSegments remain valid evidence-backed results, but their collection must not be presented as exhaustive.

### Relation and completeness

The dimensions are intentionally separate.

| Relation | Completeness | Meaning |
|---|---|---|
| `partial` | `complete` | inside and outside coverage are established and no additional target coverage remains unresolved |
| `partial` | `incomplete` | partial is already proven, but additional or altered target coverage may remain hidden |
| `inside` | `complete` | all reconstructable route coverage is known to remain inside |
| `inside` | `incomplete` | inside is proven, but exact target-area route coverage remains partially unobserved |
| `outside` | `complete` | no positive-length target coverage exists and no target-relevant uncertainty remains |
| `unknown` | `incomplete` | evidence is insufficient to determine the relation because unresolved target-relevant uncertainty remains |

Under the current v0.1 relation semantics:

- `unknown` implies `incomplete`;
- `outside` implies `complete`;
- `inside` and `partial` may be either complete or incomplete.

### Auditability requirement

An `incomplete` assessment must be explainable.

The assessment must retain or reference one or more unresolved target-relevant uncertainty records sufficient to identify:

- the affected CanonicalTrack interval, continuity break, or quality issue;
- why the uncertainty is relevant to the TargetArea;
- the provenance of the evidence/algorithm that left it unresolved.

This supporting uncertainty information is not a new core entity. Its current representation is defined in the schema and ADR-0011 below.

Resolved or target-irrelevant uncertainties may remain diagnostic provenance but do not force `incomplete`.

### Consequences

- `relation != unknown` must never be used as a proxy for complete reconstruction.
- A `partial, incomplete` assessment may expose known TargetSegments while explicitly stating that more coverage may exist.
- A gap elsewhere in the activity does not automatically make coverage incomplete for every TargetArea.
- Downstream route-network aggregation must be able to distinguish exhaustive TargetSegment sets from known-but-incomplete sets.
- Confidence scores are not part of the v0.1 completeness contract.

## ADR-0008 — Cross-source Activity identity is explicit, never similarity-implied

Activity has a stable project-local identity.

Source-native identifiers belong to source provenance and are namespaced by their source; they are not globally valid Activity identifiers.

v0.1 never infers cross-source Activity identity solely from approximate similarity in:

- timestamp;
- duration;
- distance;
- route geometry;
- activity type;
- any weighted combination of those fields.

When two TrackSources are already explicitly known to describe the same real-world event, they may belong to one Activity.

When identity has not been explicitly established, the records remain separate Activities.

Cross-source reconciliation is an explicit, auditable process outside the v0.1 spatial core. A future adapter/runtime may propose candidate matches, but candidate similarity cannot itself merge Activities.

No cross-source reconciliation entity is added to the v0.1 core.

### Reconciliation compatibility

A future reconciliation mechanism must preserve:

- the original Activity records/identities or their audit lineage;
- all TrackSource provenance;
- the basis and provenance of the equivalence decision;
- the ability to distinguish proposed, accepted, and rejected matches.

Reconciliation is not part of the local spatial core.

### Consequences

- local-file v0.1 does not need approximate Activity deduplication;
- source adapters can be added later without changing CanonicalTrack or spatial semantics;
- one Activity may still own multiple TrackSources when sameness is explicit;
- similarity search may assist review but cannot mutate identity;
- repeated ingestion of the same source evidence remains a separate idempotency concern from cross-source equivalence.

## ADR-0009 — Manual decisions are auditable overlays, not mutations of SpatialAssessment

SpatialAssessment remains immutable algorithmic evidence.

Manual review is represented by a first-class **ManualDecision** audit-layer record linked to an exact SpatialAssessment version.

ManualDecision is not one of the six v0.1 spatial-core entities. It belongs to the review/runtime extension layer because spatial reconstruction is valid without human review and because manual decisions have an independent audit lifecycle.

A ManualDecision must preserve at least:

- stable decision identity;
- exact referenced SpatialAssessment identity/version;
- decision scope or task context;
- task-facing relation chosen by the reviewer;
- reason/rationale;
- actor or decision-source provenance;
- decision timestamp;
- lifecycle provenance such as superseding/revocation linkage when later changed.

A ManualDecision never rewrites:

- SpatialAssessment.relation;
- SpatialAssessment.coverage completeness;
- TargetSegments;
- CanonicalTrack;
- source evidence.

### Effective result

The task-facing effective classification is a derived projection:

~~~text
algorithmic SpatialAssessment
        +
applicable ManualDecision
        ↓
effective task-facing classification
~~~

The projection must expose both the algorithmic result and the manual decision provenance.

Without an applicable ManualDecision, the effective task-facing relation is the algorithmic relation.

The exact precedence/resolution policy for multiple applicable decisions is a runtime concern, but it must be deterministic and auditable.

### Scope boundary

A manual decision may change task-facing interpretation, but it does not fabricate spatial evidence.

If a reviewer possesses new track evidence that changes the spatial facts, that evidence should enter the evidence/normalization pipeline and produce a new algorithmic assessment rather than being encoded as an override.

Likewise, a manual relation override does not delete or synthesize TargetSegments.

### Lifecycle

Manual decisions are append-only audit facts.

A correction, replacement, or revocation must preserve the prior decision and reference it rather than destructively editing history.

This supports an independent lifecycle from SpatialAssessment.

### Consequences

- EC-24 can be represented without changing the six spatial-core entities;
- the deterministic spatial core never needs human-review logic;
- manual review remains a separate runtime capability;
- downstream consumers can explicitly choose algorithmic or effective task-facing classification;
- audit can reconstruct why an effective classification differed from the algorithmic result.

## ADR-0010 — Core invariants and change control

The following may not be changed as an implementation convenience:

- raw source evidence is immutable;
- Activity identity is not inferred from cross-source similarity;
- TrackSource is distinct from CanonicalTrack;
- normalized observations remain auditable;
- no geometry is inferred across continuity breaks;
- timestamps and telemetry are optional for spatial validity;
- TargetArea is versioned and uses valid Polygon/MultiPolygon area geometry;
- SpatialAssessment is Track × TargetArea-version specific;
- missing usable route geometry does not become `outside`;
- relation is `inside | partial | outside | unknown`;
- target-coverage completeness is distinct from relation;
- TargetSegment is maximal, continuous, positive-length, ordered, and parent-traceable;
- TrackPosition supports interpolated boundary positions;
- ManualDecision never mutates algorithmic spatial evidence;
- assessment geometry uses a common declared canonical spatial reference.

Changes to these invariants require an explicit contract/version decision, updates to the domain model, cases and fixtures, and a roadmap update when scope or public contracts materially change. Failing tests do not justify weakening accepted requirements.

## ADR-0011 — Open-ended coverage uncertainty

Keep the six entity identities, original source evidence, TrackPosition, and shared `common.schema.json#/$defs/trackRange` unchanged.

Within `spatial-assessment.schema.json` only, add a dedicated closed-object `$defs.coverageUncertaintyRange` used by `coverage_uncertainties[].affected_track_range`. It requires exactly the fields `start` and `end`, with exactly three mutually exclusive valid variants:

| Variant | start | end | Meaning |
|---|---|---|---|
| bounded | TrackPosition | TrackPosition | Both real parent neighbors exist; positions are ordered |
| leading | null | TrackPosition | No positioned source neighbor on the leading side |
| trailing | TrackPosition | null | No positioned source neighbor on the trailing side |

Both-null, omitted endpoints, and extra properties are invalid.

Null has one narrow meaning: **no positioned source neighbor is available on that side of the gap**. It is not a virtual TrackPosition, a coordinate, positive/negative infinity, a zero-length interval, a movement claim, or a route reconstruction. Leading/trailing are evidence extents, not spatial geometry. Ordinary `trackRange` remains two-ended and non-null everywhere else.

### Semantic and authority checks

Layer A checks the exact three shape variants and rejects both-null, omitted, malformed, and extra-property forms.

Layer B validates every present TrackPosition against its parent; bounded endpoints are ordered. Because a standalone SpatialAssessment does not contain the authoritative quality/spatial gap record, only an assembly verifier receiving the exact verified spatial proof can establish the full cross-layer claim:

- each unresolved target-relevant gap is represented exactly once;
- the null side and existing neighbor match the same original spatial Gap and ingestion provenance;
- resolved or target-irrelevant gaps produce no CoverageUncertainty;
- source vs quality causes and algorithm/evidence provenance remain distinguishable;
- a point-anchor substitute is rejected even if it is schema-valid;
- absent endpoints must never authorize TargetSegment, interpolation, or other geometry.

This distinction is deliberate: schema validity alone does not prove evidence equivalence.

The schema version is `0.1.0`; bounded instances retain their meaning. No other range nullability is broadened. Changes to instance semantics or compatibility require explicit version review. Preserve exact null-side/neighbor and provenance tests, reject point-anchor substitutes, and verify production-derived FIT/GPX controls with source and isolated-wheel tests.

## ADR-0012 — Canonical assembly snapshots and semantic geometry

`verify_spatial_entities` validates the **canonical assembly snapshot** for the supplied, independently verified authority, not every possible schema-valid entity with semantically equivalent geometry.

There are two distinct checks:

1. Semantic lineage: exact ordered parent range, vertex count and sequence, positive geometry, and the documented bounded coordinate comparison. Use the minimum of 1e-12 degrees, eight ULPs at parent/interpolation operand scale, and one quarter of the regenerated interval length. No epsilon decides positive length or changes intervals.
2. Immutable snapshot: every decoded entity field must equal the canonical payload implied by that authority and assembly algorithm. Compare canonical JSON, including numeric representation, rather than Python equality. Different coordinates (even within semantic tolerance), unbound extensions, bool/integer substitutions or different numeric payloads cannot claim the same generated revision.

A one-ULP input can be semantically valid but snapshot-invalid (`M2D_CANONICAL_SNAPSHOT_MISMATCH`), without `M2D_GEOMETRY_REGEN_MISMATCH`.

Object member order and whitespace have no semantic meaning under the frozen schema conventions. They are accepted when strict parsing yields the same canonical payload. `bundle.to_json()` then yields identical canonical bytes. Duplicate keys, including equal values and escaped aliases, are rejected recursively before any normalization. Non-finite numbers, overflow, nonzero binary64 underflow and invalid UTF-8 strings fail closed.

### Version and identity

Assembly algorithm `0.1.1` serializes `snapshot_policy = m2d-canonical-payload-v1` in assessment algorithm parameters. `m2d-prereference-seed-v1` retains its seed construction, with the new algorithm version included. The algorithm version is bound into the revision. Core schema and upstream algorithm versions are separate.

The seed binds the exact spatial proof (itself bound to ingestion, quality and target authority), ordered segment payloads and unresolved uncertainty payloads. SHA-256-derived assessment/ordinal-specific segment tokens are determined before reciprocal references are constructed. Hashing final mutually referencing objects to a fixed point is forbidden. ID/revision suffixes retain 160/192-bit truncation; these are collision-resistant implementation identifiers, not mathematical collision-free identities or Activity reconciliation. Any persistent runtime must enforce immutable revision uniqueness rather than treating a token as a substitute for content verification.

No API permits caller-supplied extensions to be added to an existing generated snapshot. The frozen schemas still permit extensions in other schema-valid entities; a future assembly policy supporting such inputs must bind them into a versioned seed and output contract.

### Independence and error semantics

The verifier independently derives maximal ranges, uncertainties, identities and whole expected payloads without invoking the producer. Its semantic and schema checks run before whole-payload comparison. Shared regeneration, numerical comparison, serialization and hashing are narrow primitives, not independent oracles; existing fixture scenario comparisons, hand-checked geometry, and actual shared-primitive mutations remain required.

Unexpected authority, numerical or verifier failures produce explicit failure outcomes/codes, never empty successful coverage. Spatial proof verification remains the first gate; additional exact serialized metadata comparison closes Python bool/int equality ambiguity without adding spatial inference.

### Constraints

The bounded fixture semantic validator is a distinct check. The six frozen entities, relation/completeness, maximality, original parent indices, evidence ownership and ADR-0011 null semantics remain unchanged. This assembly rule does not change the core entity schemas.

Accepting arbitrary tolerance-equivalent geometry under the existing seed/revision is prohibited because the seed does not authorize those changed payloads. Rehashing mutually referencing final entities is not a remedy. Rounding, snapping or buffering the target to hide the mismatch is also rejected.

Future changes to acceptance, payload fields, numeric regeneration, seed construction or numerical comparison require an explicit assembly algorithm version decision and regression updates. They must not silently reinterpret existing immutable snapshots.
