# Implementation Dossier — com.unity.nuget.mono-cecil 1.11.6

- Scope: `com.unity.nuget.mono-cecil@1.11.6#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 10 (baseline_ranked, score 0.1201) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.nuget.mono-cecil` version `1.11.6`
- Display name: Mono Cecil
- Description: The mono cecil library from https://www.nuget.org/packages/Mono.Cecil/

This package is intended for internal Unity use only. Most Unity users will be better suited using the existing community tooling.
To avoid assembly clashes, please use this package if you intend to use Mono.Cecil.
- Unity version field: `2019.4`
- Dependencies declared: none
- Source availability: 1 files · Samples: 0 in-scope files · Tests: 6 in-scope files · Docs: 5 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 1 · Types detected: 1 · Namespaces: 0

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.Nuget.Mono-Cecil | - | Editor / - | UNITY_INCLUDE_TESTS |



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
- File types in scope: `.meta` x13, `.md` x4, `.dll` x4, `.json` x2, `.p7m` x1, `(none)` x1, `.cs` x1, `.asmdef` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.nuget.mono-cecil; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.nuget.mono-cecil@1; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.nuget.mono-cecil-1.11.6/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)