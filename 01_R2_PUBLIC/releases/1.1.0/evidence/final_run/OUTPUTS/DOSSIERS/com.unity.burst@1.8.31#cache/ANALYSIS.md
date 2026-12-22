# Implementation Dossier — com.unity.burst 1.8.31

- Scope: `com.unity.burst@1.8.31#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 4 (baseline_ranked, score 0.4311) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.burst` version `1.8.31`
- Display name: Burst
- Description: Burst is a compiler that translates from IL/.NET bytecode to highly optimized native code using LLVM.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.mathematics` 1.2.1, `com.unity.modules.jsonserialize` 1.0.0
- Source availability: 79 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 51 docs; 1 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 79 · Types detected: 239 · Namespaces: 7

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.Burst.Editor | Unity.Burst | Editor / - | - |
| Unity.Burst | - | all / - | - |
| Unity.Burst.CodeGen | Unity.Burst | Editor / - | - |

Unity base-class usage (source-derived): `ScriptableObject` x2, `EditorWindow` x1, `SettingsProvider` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 21:

| Attribute | File | Line |
|---|---|---|
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 26 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 32 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 42 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 55 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 62 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 75 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 82 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 95 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 105 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 111 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 121 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 130 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 140 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 146 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 156 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs | 164 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstPlatformAotSettings.cs | 927 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Runtime\BurstCompiler.cs | 102 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Runtime\Editor\BurstLoader.cs | 23 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Unity.Burst.CodeGen\ILPostProcessingLegacy.cs | 73 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Unity.Burst.CodeGen\ILPostProcessingLegacy.cs | 758 |

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.burst-1.8.31\package\Editor\BurstMenu.cs)

```csharp
[MenuItem(EnableBurstCompilationText, false, 1)]
        private static void EnableBurstCompilation()
        {
            ChangeOptionSafely(() => BurstEditorOptions.EnableBurstCompilation = !BurstEditorOptions.EnableBurstCompilation);
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 6 files
- IDisposable implementations in 1 files
- Event declarations: 4
- Registration/dispatch call sites: 16
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 48
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 4
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x102, `.cs` x79, `.dll` x47, `(none)` x12, `.exe` x9, `.a` x6, `.md` x3, `.lib` x3, `.asmdef` x3, `.json` x2


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.burst; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.burst@1; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)