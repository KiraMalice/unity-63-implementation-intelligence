# API Evidence Card Standard — Unity 6.3

Status: Active retrieval standard. Target baseline: Unity Editor 6000.3 / 6000.3.28f1 unless a task records another exact revision. Package APIs must name their exact package version independently of Editor version.

An API Evidence Card is a claim-level record between a package dossier and an implementation decision. A dossier is a locator; the card records exactly what a particular source proves.

## 1. Card granularity

| Kind | Purpose |
|---|---|
| declaration | Exact type/member/overload/signature |
| behavior | Runtime or Editor semantics beyond declaration |
| lifecycle | Creation, ownership, invalidation, reload and cleanup |
| integration | Required assemblies, dependencies, order and call sequence |
| compatibility | Unity/package/platform/backend/version constraints |

Do not merge declaration proof and behavior proof. A declaration establishes that a member exists in the inspected version; it does not establish all runtime semantics.

## 2. Required fields

| Field | Meaning |
|---|---|
| card_id | Stable ID, e.g. API-UNITYEDITOR-0001 |
| claim | One precise, verifiable statement |
| card_kind | declaration / behavior / lifecycle / integration / compatibility |
| unity_editor | Exact Editor version and revision when known |
| package | Exact package ID, version and source, or Not Applicable |
| symbol | Namespace, declaring type, member, overload and generic constraints |
| assembly | Owning assembly and relevant asmdef/reference |
| signature | Exact declaration if rights permit; otherwise a pointer/transcription |
| primary_source | Official documentation URL or exact installed/versioned source |
| source_locator | File path plus line range, XML member ID, heading or stable locator |
| source_revision | Package revision/commit/hash if established; otherwise Unknown |
| evidence_level | E0–E5 from section 3 |
| scope | Editor/runtime, platform, backend, threading and lifecycle context |
| supports | Claims actually supported |
| does_not_prove | Plausible but unsupported claims and omissions |
| validation | Compile fixture, test/experiment ID, or Not Run |
| rights | rights_classification, rights_note and permitted publication boundary |
| retrieved_at / reviewed_at | ISO dates and timezone |
| related_records | Dossier, recipe, workflow, assembly, type and test references |

Never invent a source path, line number, source revision, package version, test ID or rights permission. Use Unknown / Not recorded.

## 3. Evidence levels

| Level | Name | Establishes |
|---|---|---|
| E0 | INDEX_ONLY | Catalogue or index points to a candidate; underlying evidence not inspected |
| E1 | DOCUMENTED | Official documentation for the exact version describes the symbol or behavior |
| E2 | SOURCE_INSPECTED | Exact installed/versioned source declaration or implementation inspected; execution not established |
| E3 | COMPILED | Minimal fixture compiled in the stated Editor/package environment; runtime behavior not established |
| E4 | EXECUTED | Deterministic test or recorded experiment exercised the claim and retained artifacts |
| E5 | INTEGRATION_VERIFIED | Verified in the actual consuming project/package workflow, with environment and artifacts |

A source-deep-scanned dossier is a package coverage statement; it does not automatically promote every API inside it to E2–E5. A metadata-only dossier remains E0 for signatures unless separate evidence is attached.

## 4. Required “does not prove” statement

Examples:
- A type index does not prove an overload exists.
- XML documentation does not prove runtime semantics.
- A package version string does not prove an exact upstream source commit.
- Source inspection does not prove compilation or execution.
- A passing unit test does not prove other platforms or consumer projects work.
- ILLUSTRATIVE or DOCUMENTED_ONLY recipes are not tested implementations.
- Public repository access does not grant redistribution rights.

## 5. Copy-ready template

```yaml
card_id: API-<DOMAIN>-0001
title: <symbol or claim>
claim: <single verifiable claim>
card_kind: declaration
unity_editor: 6000.3.x
unity_revision: UNKNOWN
package_id: null
package_version: null
package_source: null
namespace: null
declaring_type: null
member: null
overload: null
assembly: null
signature: null
primary_source: null
source_locator: null
source_revision_or_hash: UNKNOWN
evidence_level: E0
scope:
  execution_context: UNKNOWN
  platform: UNKNOWN
  backend: UNKNOWN
  threading: UNKNOWN
  lifecycle: UNKNOWN
supports: []
does_not_prove: []
validation:
  fixture: null
  test_or_experiment_id: null
  result: NOT_RUN
  artifact: null
rights_classification: UNKNOWN
rights_note: null
retrieved_at: null
reviewed_at: null
related_records: []
```

## 6. Retrieval and authoring workflow

1. Route through the package index to the exact package/version dossier.
2. Check provenance and rights before opening or reproducing source.
3. Follow the source pointer to official documentation or exact installed PackageCache/versioned source.
4. Inspect declaration and implementation separately where the claim requires both.
5. Record symbol, assembly, version, scope and exact source locator.
6. Build a minimal compile fixture for consequential signatures/overloads.
7. Add a deterministic behavior test when the claim concerns semantics or lifecycle.
8. Attach logs/XML/source locator and environment metadata.
9. State what the evidence does not prove.
10. Link the card to the dossier, API partition, recipe, workflow and tests.

If source is restricted, keep only permitted metadata and a source pointer. Do not copy restricted source into a card or broadly shared page.

## 7. Camera Zones V0.5 case

The V0.5 verification report states that the Input System 1.20.1 dossier was metadata/revision-declared-only for the API claim, while `Keyboard.current` and `ButtonControl.wasPressedThisFrame` were inspected in installed PackageCache source. This supports SOURCE_INSPECTED for the declarations actually opened, not a complete evidence card: the report does not preserve exact source paths, line ranges, source hash or an isolated compile fixture for each symbol. Those fields remain to be captured.

The package dossier is a locator, not proof of those declarations. The project's general compilation and PlayMode results do not automatically establish every Input System contract.

## 8. Maintenance and acceptance

- Re-review cards when Editor or package versions change.
- Never silently promote an evidence level.
- Mark superseded cards with replacement links and retain historical records.
- A complete card fills each field or explicitly states Unknown / Not Applicable, includes a “does not prove” statement and preserves rights.
- Consequential signatures normally require E2; compile claims require E3; behavioral guarantees require E4 or E5.
