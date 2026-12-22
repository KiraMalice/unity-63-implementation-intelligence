# Implementation Dossier — com.unity.searcher 4.9.5

- Scope: `com.unity.searcher@4.9.5#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 35 (computed_estimate, score 0.1930) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.searcher` version `4.9.5`
- Display name: Searcher
- Description: General search window for use in the Editor. First target use is for GraphView node search.
- Unity version field: `6000.0`
- Dependencies declared: none
- Source availability: 18 files · Samples: 32 in-scope files · Tests: 11 in-scope files · Docs: 7 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 14 · Types detected: 24 · Namespaces: 2

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.Searcher.Editor | - | Editor / - | - |
| Unity.Searcher.EditorTests | Unity.Searcher.Editor, Unity.Searcher.EditorSamples | Editor / - | UNITY_INCLUDE_TESTS |

Unity base-class usage (source-derived): `EditorWindow` x1



## 2.3 Entry points and execution flows

No attribute-based entry points detected in scanned source. Entry behavior derives from public API contracts; see API index and official documentation. [UNKNOWN where no source evidence exists]


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 0 files
- IDisposable implementations in 0 files
- Event declarations: 0
- Registration/dispatch call sites: 1
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 0
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 0
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x47, `.cs` x14, `.ttf` x12, `.png` x4, `.md` x3, `.json` x2, `.asmdef` x2, `.uxml` x2, `.p7m` x1, `(none)` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.searcher; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.searcher@4; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.searcher-4.9.5/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)