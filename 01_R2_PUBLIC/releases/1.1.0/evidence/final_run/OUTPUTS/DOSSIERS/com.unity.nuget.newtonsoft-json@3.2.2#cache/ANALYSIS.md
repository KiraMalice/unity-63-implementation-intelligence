# Implementation Dossier — com.unity.nuget.newtonsoft-json 3.2.2

- Scope: `com.unity.nuget.newtonsoft-json@3.2.2#cache` (PackageCache/registry)
- Evidence tier: **TIER_B;TIER_E** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 11 (baseline_ranked, score 0.0681) · Expected depth: standard
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- No package.json found in captured scope. Identity from baseline catalogue: `com.unity.nuget.newtonsoft-json` 3.2.2, scope `com.unity.nuget.newtonsoft-json@3.2.2#cache`.
- Source availability: 0 (none) · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 5 docs; 3 xml-doc files


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 0 files
- IDisposable implementations in 0 files
- Event declarations: 0
- Registration/dispatch call sites: 0
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 0
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 0
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: 


## Implementation evidence (binary/API-backed)

This scope is precompiled. Analysis relies on the lossless API index, XML documentation, samples and tests rather than source. No decompilation performed (see DECOMPILATION_ELIGIBILITY.csv). [UNKNOWN for private implementation internals]


## Composition role

This package delivers metadata, configuration, assets or package grouping rather than a managed implementation. See dependency list and included file inventory.


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.nuget.newtonsoft-json; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.nuget.newtonsoft-json@3; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.nuget.newtonsoft-json-3.2.2/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)