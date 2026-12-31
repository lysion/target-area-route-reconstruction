# Target Area Route Reconstruction

Find useful personal trail-running training segments and repeatable route combinations from historical activity tracks. Maps and spatial reconstruction support the training decisions; they are not the endpoint.

## Workflow

1. Inventory private historical FIT/GPX files and reconcile them with activity records.
2. Use the existing deterministic single-track core to reconstruct observed, direction-valid segments and measure terrain.
3. Review repeated-passage evidence and assemble a small set of practical training routes; expand only when the results justify it.

Start with a training region and nearby observed connections, not a fixed administrative clipping boundary. Public maps supplement historical evidence; unobserved connections and unknown terrain/access remain unverified.

## Start with a local inventory

Run from the repository root, using an explicitly selected private archive directory:

```sh
python scripts/inventory_local_tracks.py /path/to/private/archive > /path/outside/repository/track_inventory.json
```

This read-only, standard-library command lists FIT/GPX files, sizes, SHA-256 digests, identical-byte copies and read failures. It does not parse tracks, identify activities, determine area membership or measure telemetry coverage. Reconcile the resulting private manifest with platform activity lists before claiming historical coverage. Keep the input and output outside Git; do not paste private manifest contents into public issues.

## Current boundaries

M0–M2 are accepted with limitations: local single-activity FIT/GPX normalization, quality checks, area relation/clipping, GeoJSON/offline map export and conditional speed/pace overlays. Multi-track networks, terrain/performance ranking and route recommendations remain unimplemented. No published release or installed agent skill.

The unmerged M3 stack is preserved in [draft #36](https://github.com/lysion/target-area-route-reconstruction/pull/36), not accepted. Its batch scaling/task-time requirements remain open.

- [Roadmap](ROADMAP.md) — four research deliverables and verification gates.
- [Working rules](AGENTS.md) — scope and privacy.
- [Core support boundaries](docs/v0.1-support-boundaries.md), [domain model](docs/domain-model.md), [schemas](schemas/README.md), [frozen decisions](docs/decisions/).
- [Historical docs](https://github.com/lysion/target-area-route-reconstruction/tree/26f15cc2c494543c44c4d11ae4d92ba7e6f2f09a/docs) — superseded reports, not active tasks.
