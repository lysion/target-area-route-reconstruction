# Target Area Route Reconstruction

A toolkit for evidence-backed personal trail-running training networks. Its purpose is to identify valuable training segments from historical activity tracks and assemble practical, repeatable routes for specific training objectives. Target-area assessment, clipping and maps are supporting tools.

## Intended outcomes

- A private inventory of relevant historical trail and mountain-running activities.
- A directed route network with repeatable segments, terrain measures and individual traversal-performance evidence.
- Segment selection and connected route combinations for climbing, hill repeats, descents, running economy and endurance.
- Course-profile matching for race preparation and verified GPX/GeoJSON route export.

Prioritize actual recorded traversals in the selected training region and nearby usable connections. Public-map evidence is supplemental; unknown paths, access conditions and missing metric values are never invented.

## What works today

The merged v0.1 core (M0–M2) processes one local FIT/GPX activity: normalization, quality checks, target-area relation and clipping, GeoJSON and offline map export, and conditional speed/pace overlays. M2 was accepted with limitations. Multi-activity networks, elevation/heart-rate segment analysis, route combination and recommendations are not implemented. There is no published release or installed agent skill.

The original six-entity domain, schemas, evidence and tests remain intact. The unmerged M3 persistence and resource-control stack is preserved in [parked draft #36](https://github.com/lysion/target-area-route-reconstruction/pull/36), not accepted or merged. Its F6 scaling/task-time requirements remain open.

## Project navigation

- [Current roadmap](ROADMAP.md) — P0–P6, deliverables and acceptance criteria.
- [Working rules](AGENTS.md) — development and privacy constraints.
- [Frozen core contract](docs/domain-model.md), [core API, support boundaries and final verification](docs/v0.1-support-boundaries.md), [schemas](schemas/README.md), and [frozen decisions](docs/decisions/).
- [Previous roadmap](https://github.com/lysion/target-area-route-reconstruction/blob/94c43b76c23eaa24da5a0ff560abfc69fe890072/ROADMAP.md) and [historical documentation index](https://github.com/lysion/target-area-route-reconstruction/blob/94c43b76c23eaa24da5a0ff560abfc69fe890072/README.md) — preserved baseline, not the active development plan. Superseded progress, audit and implementation records are available in the [pre-cleanup documentation snapshot](https://github.com/lysion/target-area-route-reconstruction/tree/26f15cc2c494543c44c4d11ae4d92ba7e6f2f09a/docs), not the current directory.

Keep personal activity history, coordinates, health telemetry, generated route maps, database backups and GPX files outside this public repository. Commit only synthetic or explicitly privacy-reviewed fixtures.
