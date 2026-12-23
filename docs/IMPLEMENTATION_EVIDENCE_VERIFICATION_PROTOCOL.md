# Implementation Evidence & Verification Protocol

This protocol standardizes the path from user requirements to retrieved Unity evidence, implementation decisions, tests and reproducible handoff artifacts. It formalizes requirement-to-evidence traceability, reusable verification profiles, executable fixture criteria, standardized run artifacts and baseline-first performance evaluation.

This is a procedure and template. It does not claim that every workflow in the corpus already has a tested executable fixture.

## 1. Requirement-to-evidence matrix

Use one row per independently testable requirement.

| Field | Meaning |
|---|---|
| requirement_id | Stable identifier, e.g. CZ-RQ-001 |
| requirement | Observable behavior or constraint |
| priority | Must / Should / Could |
| authority | User instruction, project spec, official API contract, existing behavior or illustrative example |
| target_scope | Project, package, assembly, Editor/runtime, platform and version |
| retrieval_route | Specialist page, package ID/version, exact GitHub path/source locator |
| evidence_claim | Technical claim needed to implement |
| evidence_level | INDEX_ONLY / DOCUMENTED / SOURCE_INSPECTED / COMPILED / EXECUTED / INTEGRATION_VERIFIED |
| implementation | Files, types, methods, serialized fields or assets |
| verification_profile | VP-01 to VP-08 |
| expected_result | Objective pass condition |
| artifact | Log, XML, screenshot/video, build report, hash list or source locator |
| status | NOT_STARTED / RETRIEVED / IMPLEMENTED / VERIFIED / FAILED / BLOCKED / NOT_RUN |
| gap | Missing evidence or reason a test is blocked/not applicable |

Rules: assign stable IDs before implementation; preserve requirement authority; link consequential decisions to inspected evidence; link testable Must requirements to a verification profile and expected result; code existence or compilation alone does not make a requirement VERIFIED; keep BLOCKED and NOT_RUN reasons visible.

Copy-ready matrix:

| Requirement ID | Requirement / authority | Retrieval route / exact evidence | Implementation target | Verification / expected result | Artifact | Status / gap |
|---|---|---|---|---|---|---|
| RQ-001 | [observable requirement] | [page, package/version, source locator] | [files/symbols] | [profile, action, pass condition] | [artifact path/ID] | NOT_STARTED |

## 2. Executable reference fixture standard

A fixture is an executable proof object for one narrow technical claim, not merely a sample snippet.

Every published fixture includes:
- Stable fixture ID and narrow purpose.
- Exact Unity Editor revision and package IDs/versions/source.
- Required assemblies, asmdefs, dependencies and platform/backend scope.
- Complete minimal source files and required assets/settings.
- Clean setup/import procedure.
- Deterministic test or compile entry point.
- Expected result and failure conditions.
- Actual compile/test result, Unity Test Runner XML or build log, and run ID.
- Rights classification and allowed publication boundary.
- Known exclusions and claims the fixture does not establish.

| Status | Meaning |
|---|---|
| ILLUSTRATIVE | Example only; no execution claimed |
| DOCUMENTED_ONLY | Procedure documented, not executed |
| SOURCE_DERIVED_UNTESTED | Derived from inspected source, not executed |
| COMPILED | Fixture compiled in stated environment |
| TESTED | Stated test ran and passed |
| INTEGRATION_VERIFIED | Passed in consuming package/project workflow |

A test file existing does not prove the test ran. Promotion requires reproducible setup, explicit version scope, retained run output and permissible rights. If redistribution is restricted, publish a permissible interface-only fixture or metadata/pointer record instead.

## 3. Verification profiles

Select profiles based on task risk and deliverable. Each profile proves only its recorded scope.

### VP-01 — EditMode / deterministic logic
For pure logic, serialization helpers, Editor services, validators and deterministic data operations. Record Editor revision, Test Framework version, test asmdef, exact test names/discovery, fixture, expected result, run ID, counts and XML/log. A passing EditMode suite does not prove runtime input or scene traversal.

### VP-02 — PlayMode / runtime lifecycle
For MonoBehaviour lifecycle, frame-driven transitions, input, camera ownership, scene load/unload and cleanup. Record scene/serialized setup, input provider/device, frame ordering, action sequence, expected observation, test/run ID and XML/log. A passing PlayMode test does not prove live user interaction or every platform.

### VP-03 — Manual Editor interaction
For inspectors, UI Toolkit, Scene View handles/picking, Undo/Redo, foldouts, context menus and state restoration. Record Unity revision, relevant display/window setup, starting asset/scene and selection, exact interaction sequence, expected visible and persisted result, screenshot/video/log and operator observation. Label it MANUAL; do not imply automation.

### VP-04 — Clean consumer install
For package distribution readiness. Record clean project and Editor version, installation source, manifests/lock file, resolved dependencies, Runtime/Editor compile, sample import, applicable tests, validation and logs. A build in the developer's project does not prove consumer installation.

### VP-05 — Player build / platform
Record target platform, architecture, backend, build configuration, scenes, build invocation/settings, output path/size/hash, errors/warnings and target-device smoke test where claimed. A successful Player build alone does not prove device runtime behavior.

### VP-06 — Migration / serialized compatibility
Record untouched baseline and hashes, old/new schema, legacy fixtures (partial, null, malformed and intentionally empty where relevant), migration action, idempotence, identity/field preservation, save/close/reopen verification, rollback and before/after artifacts. Unit tests do not replace representative scene/prefab save/reopen checks.

### VP-07 — Performance / regression
1. Capture untouched baseline before modifications.
2. Keep project, scene, Editor revision, hardware, build configuration, target, input and profiler settings identical.
3. Define warm-up and measurement windows.
4. Collect at least three equal-duration runs for baseline and modified build.
5. Report median and p95, sample counts and discarded runs/reasons.
6. Record CPU/GPU where relevant, frame time, GC allocations/frame, memory and profiler overhead.
7. Separate Editor overhead from Player runtime behavior.
8. If no paired baseline exists, report NOT ESTABLISHED. Never reconstruct it from memory.

### VP-08 — Cross-package integration
Record versions and ownership for each package, assembly dependency edges, initialization order, event ownership/unsubscription, failure handling, platform constraints and the integration test demonstrating the interaction.

## 4. Standard verification artifact contract

Every automated test/build should produce a metadata record and retain its original output.

Required metadata: run_id, task_id, requirement_ids, profile_id, ISO timestamp/timezone, agent/model identity only when known, exact Unity revision, OS/platform/architecture/backend, package IDs/versions/sources, project fingerprint and manifest/lock state, exact command/procedure, covered scope, result, discovered/passed/failed/skipped/inconclusive counts, warnings, original artifact paths and limitations.

JSON template:

```json
{
  "schema_version": 1,
  "run_id": "RUN-YYYYMMDD-0001",
  "task_id": "TASK-ID",
  "requirement_ids": [],
  "profile_id": "VP-01",
  "timestamp": null,
  "agent": {"model": "UNKNOWN", "effort": "UNKNOWN"},
  "environment": {
    "unity_editor": "6000.3.x",
    "revision": "UNKNOWN",
    "os": "UNKNOWN",
    "platform": "UNKNOWN",
    "architecture": "UNKNOWN",
    "backend": "UNKNOWN"
  },
  "packages": [],
  "project_fingerprint": null,
  "command_or_procedure": null,
  "scope": [],
  "result": "NOT_RUN",
  "counts": {
    "discovered": null,
    "passed": null,
    "failed": null,
    "skipped": null,
    "inconclusive": null
  },
  "warnings": [],
  "artifacts": [],
  "limitations": [],
  "reviewed_at": null
}
```

Native Unity XML/log/build output is primary run evidence. JSON is an index/summary, not a substitute. Never synthesize test results.

## 5. Completion gate

Task reports must include requirement matrix, exact evidence routes/locators, implementation file map, verification profile/run IDs and raw artifact paths, build config/warnings, migration baseline/rollback where applicable, performance status or NOT ESTABLISHED, unresolved gaps and rights.

| State | Rule |
|---|---|
| COMPLETE | All Must requirements VERIFIED and mandatory release gates passed |
| PARTIAL | Core behavior works but one or more Must requirements remain NOT_RUN, BLOCKED or unverified |
| FAILED | A Must requirement failed or a required release gate failed |
| BLOCKED | A prerequisite prevents meaningful implementation or verification |

Compilation or a Player build does not by itself make a task complete.

## 6. Camera Zones V0.5 case encoded

The report states that the Input System dossier provided routing but was metadata/revision-declared-only for the relevant API claim. The installed PackageCache was separately inspected for Keyboard.current and ButtonControl.wasPressedThisFrame. The report does not record exact source locators and hashes for those declarations. Seven automated tests passed, but the full manual Editor/live-input matrix was not run. The Player build succeeded but retained 486 shader warnings. No untouched baseline or repeated profiler runs existed, so performance improvement was NOT ESTABLISHED.

These are evaluation-specific observations, not universal package results.

## 7. Adoption rules

Use the traceability matrix for substantial tasks; scale it down for small changes. Select verification profiles by risk and deliverable. Promote reference fixtures only after execution. Keep raw artifacts with summary metadata. Preserve version and rights scope. Append run records; never overwrite history.
