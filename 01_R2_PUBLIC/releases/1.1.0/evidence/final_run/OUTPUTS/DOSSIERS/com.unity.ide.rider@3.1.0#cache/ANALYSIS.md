# Implementation Dossier — com.unity.ide.rider 3.1.0

- Scope: `com.unity.ide.rider@3.1.0#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Attribution required` · Publication: `include-with-notices`
- Priority: 8 (baseline_ranked, score 0.2276) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.ide.rider` version `3.1.0`
- Display name: JetBrains Rider Editor
- Description: The JetBrains Rider Editor package provides an integration for using the JetBrains Rider IDE as a code editor for Unity. It adds support for generating .csproj files for code completion and auto-discovery of installations.
- Unity version field: `6000.0`
- Dependencies declared: none
- Source availability: 43 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 10 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 43 · Types detected: 50 · Namespaces: 7

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.Rider.Editor | GUID:0acc523941302664db1f4e527237feb3, GUID:27619889b8ba8c24980f49ee34dbb44a | Editor / - | UNITY_2019_2_OR_NEWER |

Unity base-class usage (source-derived): `AssetPostprocessor` x1, `ScriptableObject` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 3:

| Attribute | File | Line |
|---|---|---|
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ide.rider-3.1.0\package\Rider\Editor\PluginSettings.cs | 26 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ide.rider-3.1.0\package\Rider\Editor\RiderScriptEditor.cs | 18 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ide.rider-3.1.0\package\Rider\Editor\UnitTesting\CallbackInitializer.cs | 8 |

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 0 files
- IDisposable implementations in 0 files
- Event declarations: 1
- Registration/dispatch call sites: 4
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 10
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 5
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x57, `.cs` x43, `.md` x3, `(none)` x2, `.json` x2, `.p7m` x1, `.asmdef` x1, `.dll` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Attribution required; publication boundary: include-with-notices.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.ide.rider; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.ide.rider@3; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)