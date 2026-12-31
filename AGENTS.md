# Working rules

Read README.md, ROADMAP.md and [training screening rules](docs/training-screening-rules.md) first. The screening rules govern all private research outputs and supersede older trial thresholds. The project selects specialty training segments and route combinations from personal historical trail-running, road-running and hiking evidence, prioritizing routinely used trails, roads and observed connections. Define research scope and all task-facing descriptions exclusively by observed tracks, connectivity, training purpose and practical accessibility; use place names only as location cues.

## Collaboration

- The user sets training objectives, priorities, practical constraints and confirms field conditions. ChatGPT leads data reconciliation, analysis, comparison, result verification and archiving. Use Codex for bounded code changes and reproducible processing when needed, with explicit inputs, deliverables and acceptance checks.
- Finish one usable deliverable at a time, following ROADMAP.md. Before work, identify the question, evidence, output and acceptance criteria; afterward report results, coverage, uncertainties and the next unfinished work. Save and read back accepted results after each step. Do not wait until the whole project is complete.
- Main is the sole long-term development baseline. Small documentation changes may go directly to main; substantive code changes require scoped tests and review before integration. Use short-lived branches only when needed and close/delete completed branches. Never create another progress document or stacked development branch.
- Reuse the existing evidence core; prefer small local scripts, private tables and maps. Do not build services, databases, generic adapters or UI without a demonstrated research need.

## Data and archiving

- COROS and the user's existing private training-management records are activity references; the existing private FIT/GPX archive holds original track evidence. Reconcile them by source-scoped identity and file digest; retrieve missing originals as needed. Do not duplicate or relocate the archive, create a parallel sync process, or equate file counts with activities.
- Use a single dedicated private research-results folder inside the existing training workspace. Keep a single research workbook when real results are available: activity inventory, segment catalog, repeated-pass evidence, route combinations (and race comparison if needed). Store reusable actual route/map files in the same folder and reference them from the workbook; use stable IDs to link each passage, segment and route to its evidence.
- Each research output records data cutoff, source references, sample size, missing/quality status, method or Git commit, and verification status. Update the existing workbook in place after each verified batch; preserve its revision history and original evidence. Keep intermediate scratch files only as needed. Do not save routine chat transcripts, development progress or redundant reports.
- Confirm the destination remains private before writing and read back the saved result. The public GitHub repo stores generic code, tests, synthetic fixtures and normative documentation only. Never commit real activity records, coordinates, IDs, health telemetry, inventories, backups, personal maps, data-store links/IDs or route exports; keep them out of public issues, PRs and CI logs as well.
- Run raw-data processing only in an authorized private workspace. Use synthetic or anonymized cases with no reconstructible personal location when code debugging or public tests need examples.

## Evidence and verification

- Start with all accessible history; inventory data availability before analysis. Measure useful private research outputs, not infrastructure or milestone counts.
- Preserve immutable raw evidence, activity identity, ordered lineage, travel direction, repeated passages, metric provenance and uncertainty. Never infer connectivity across gaps, fabricate telemetry, or claim terrain, technical difficulty or access without separate evidence.
- Judge segments against specific training goals; explain sample size, missing metrics, effort context and limitations. Do not label an unverified route as runnable.
- Respect the [domain model](docs/domain-model.md), [core rules](docs/core-rules.md), schemas and independent verification/regression gates. Change contracts explicitly, not to make tests pass.
- Document current usage, contracts, limitations and next deliverables only. Use Git history for development records. Distinguish planned, implemented and verified results.
