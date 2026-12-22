# Implementation Dossier — com.unity.mathematics 1.3.3

- Scope: `com.unity.mathematics@1.3.3#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `PACKAGE_METADATA_REVISION_DECLARED_ONLY`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 33 (computed_estimate, score 0.2500) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.mathematics` version `1.3.3`
- Display name: Mathematics
- Description: Unity's C# SIMD math library providing vector types and math functions with a shader like syntax.
- Unity version field: `2021.3`
- Dependencies declared: none
- Source availability: 171 files · Samples: 0 in-scope files · Tests: 157 in-scope files · Docs: 12 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 171 · Types detected: 273 · Namespaces: 6

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.Mathematics.Tests | Unity.Mathematics, UnityEngine.TestRunner | all / - | UNITY_INCLUDE_TESTS |
| Unity.Mathematics | - | all / - | - |
| Unity.Mathematics.Editor | Unity.Mathematics | Editor / - | - |

Unity base-class usage (source-derived): `PropertyDrawer` x2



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
- File types in scope: `.meta` x189, `.cs` x171, `(none)` x3, `.asmdef` x3, `.md` x2, `.json` x2, `.p7m` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.mathematics; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.mathematics@1; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.mathematics-1.3.3/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)