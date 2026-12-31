# Target Area Route Reconstruction

Use personal historical trail-running tracks to identify suitable training segments and repeatable route combinations.

## Workflow

1. Reconcile private FIT/GPX archives and activity records.
2. Reconstruct observed, direction-valid segments and measure terrain using the local evidence core.
3. Compare repeated passages and assemble practical routes for climbing, descents and endurance.
4. Compare useful local routes with target race profiles; update using new activities.

Start with familiar training areas and nearby observed connections, not fixed administrative clipping boundaries. Unknown connectors, terrain, access and telemetry remain unverified.

## Start

From the repository root, inventory an explicitly selected private archive:

```sh
python scripts/inventory_local_tracks.py /path/to/private/archive > /path/outside/repository/track_inventory.json
```

The read-only command lists FIT/GPX files, sizes, SHA-256 digests, identical-byte copies and read failures. It does not parse tracks, identify distinct activities or confirm geographic/telemetry coverage.

The current core supports local single-source normalization, quality checks, area relation/clipping, verified GeoJSON/offline map export and conditional speed/pace overlays. Multi-activity networks, terrain/performance ranking, route recommendations and trusted persistent reload are not implemented.

- [Research plan](ROADMAP.md) — next deliverables.
- [Working rules](AGENTS.md) — development and privacy.
- [Core API and limits](docs/v0.1-support-boundaries.md) — capabilities and safety boundaries.
- [Domain model](docs/domain-model.md), [core rules](docs/core-rules.md), [schemas](schemas/README.md) — normative implementation contracts.

Keep all personal records, manifests and route outputs outside the public repository.
