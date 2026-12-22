# Implementation Dossier — com.unity.render-pipelines.universal-config 17.0.3

- Scope: `com.unity.render-pipelines.universal-config@17.0.3#cache` (PackageCache/builtin)
- Evidence tier: **TIER_C** · Provenance: `EDITOR_DISTRIBUTED_SOURCE_VERIFIED`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 23 (computed_estimate, score 0.3000) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.render-pipelines.universal-config` version `17.0.3`
- Display name: Universal Render Pipeline Config
- Description: Configuration files for the Universal Render Pipeline.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.render-pipelines.core` 17.0.3
- Source availability: 2 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 4 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 2 · Types detected: 2 · Namespaces: 2

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.RenderPipelines.Universal.Config.Runtime | GUID:df380645f10b7bc4b97d4f5eb6303d95 | all / - | - |
| Unity.RenderPipelines.Universal.Config.Editor.Tests | UnityEngine.TestRunner, UnityEditor.TestRunner | Editor / - | UNITY_INCLUDE_TESTS |



## 2.3 Entry points and execution flows

No attribute-based entry points detected in scanned source. Entry behavior derives from public API contracts; see API index and official documentation. [UNKNOWN where no source evidence exists]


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
- File types in scope: `.meta` x11, `.md` x2, `.json` x2, `.cs` x2, `.asmdef` x2, `(none)` x1, `.hlsl` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.render-pipelines.universal-config; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.render-pipelines.universal-config@8dc1aab4af1d
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)