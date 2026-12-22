# Maintenance Guide — Updating the Corpus for a New Editor/Package Version

Run: `final-impl-intel-20261222-034528` · Applies to any future update of this knowledge system.

## Core rule

Never update in place. Every version gets its own isolated run tree; prior snapshots stay byte-identical
and hash-locked. The 6000.3.28f1 deliverable in this directory must remain unchanged when a newer version
is analysed.

## Procedure

### 1. Establish the new baseline (never mutate the old one)

1. Install the new Editor side-by-side via Unity Hub (do not replace 6000.3.28f1).
2. Create a fresh project for the new version (3D/URP template or the target template) or open the existing
   project with the new Editor and let UPM resolve; record `Application.unityVersion` and the Hub revision.
3. Snapshot the new corpus: copy the project's `Library\PackageCache` package folders and the built-in
   package list into a new staging area (e.g. `UNITY_SOURCE_DISCOVERY_WORKING<new-version>`).
4. Hash every baseline input into a new `INPUTS_AND_HASHES.csv` before any analysis (pattern:
   `phase0_preflight.ps1` in this run). This file is the immutability lock for the new cycle.

### 2. Create a new run tree

Create `Unity_<version>_Final_Implementation_Intelligence\` beside this directory with the same skeleton:
`CHECKPOINTS\`, `INTEGRITY\`, `LOGS\`, `OUTPUTS\`, `INPUTS_AND_HASHES.csv`, `RUN_MANIFEST.json`.
Copy the `phase*.py` scripts from this run as the starting point; every script reads/writes only its own
run tree plus read-only baseline paths.

### 3. Re-run the phase pipeline in order

Phases 0-13 of the master task apply unchanged. Version-sensitive items to re-derive (do not copy forward):

- Applicability tiers and priorities (Phase 1) — package versions change.
- Source scans, dossiers, evidence rows (Phases 2/2B) — re-scan; re-run the Phase 2B permission gate from
  scratch. A new distribution may change eligibility; never reuse an old allowlist.
- Live experiments (Phase 3) — re-run EXP-01 environment verification first; every later experiment
  depends on it. Re-record Editor/CLI/Pipeline versions in `EXPERIMENT_RECORDS.json`.
- Test execution (Phases 4/9) — re-execute fixtures on the new Editor; statuses are per-version truths.
- Retrieval validation (Phase 8) and benchmark (Phase 9) — re-measure; recall numbers do not transfer.
- Rights revalidation (Phase 11) — re-run against the new tarballs/manifests. The 18-item legal queue is
  per-distribution: re-check whether any LRQ item's evidence changed; keep human ownership either way.

Items that may be carried forward with a recorded justification: methodology documents, recipe structures
(re-verify every code sample against the new version's APIs before labelling it TESTED), fixture code
(recompile and re-execute), and the validation harness itself.

### 4. Validate and lock

1. Re-run the QA script (`phase10_qa.py` pattern): coverage counts, dossier existence, parse checks,
   graph reconciliation, baseline re-hash (QA-16 must show 0 mismatches against the NEW inputs file).
2. Regenerate `INTEGRITY\SHA256_MANIFEST.csv` over the new tree.
3. Write a checkpoint per phase; the final checkpoint records the acceptance-gate status.

### 5. Publication review (again)

Any Notion/publication update follows the same rule as Phase 13: append-only, permitted content only,
fetch-and-verify after publishing. Old Notion pages are preserved; new version pages are added as children
of the relevant hub, never overwrites.

## Rollback and drift checks

- To confirm an old snapshot is untouched, re-hash it against its own `INTEGRITY\SHA256_MANIFEST.csv`.
- If a phase script must change, copy it to a new filename (`phaseX_v2.py`) inside the new run tree and
  log the reason in that run's `LOGS\`; never edit a script inside a completed prior run.
- If the new Editor changes behaviour a dossier claims (e.g. lifecycle order), mark the old claim
  `SUPERSEDED_BY_<new-version-run>` in the NEW run's gaps register; do not edit the old dossier.

## Quick reference: what is version-locked in this run

| Lock | Value |
|---|---|
| Editor | 6000.3.28f1 (rev 8f082d2fe476) |
| CLI | 1.3.0 |
| Pipeline | 1.2.0 |
| Test framework | 1.6.0 |
| Corpus | 93 IDs / 138 scopes (Universal 3D project, accepted baseline) |
| Input hash lock | `INPUTS_AND_HASHES.csv` (43 hashed entries, QA-16) |
