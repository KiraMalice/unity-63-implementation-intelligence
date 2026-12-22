# Implementation Dossier — com.unity.collections 2.7.1

- Scope: `com.unity.collections@2.7.1#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 9 (baseline_ranked, score 0.1789) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.collections` version `2.7.1`
- Display name: Collections
- Description: A C# collections library providing data structures that can be used in jobs, and optimized by Burst compiler.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.burst` 1.8.29, `com.unity.mathematics` 1.3.2, `com.unity.nuget.mono-cecil` 1.11.6, `com.unity.test-framework` 1.4.6, `com.unity.test-framework.performance` 3.0.3
- Source availability: 174 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 22 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 172 · Types detected: 811 · Namespaces: 12

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.Collections.DocCodeSamples | GUID:e0cd26848372d4e5c891c569017e11f1 | Editor / - | UNITY_INCLUDE_TESTS |
| Unity.Collections | Unity.Burst, Unity.Mathematics, Unity.Properties, Unity.Collections.LowLevel.ILSupport | all / - | - |
| Unity.Collections.BurstCompatibilityGen | Unity.Burst, Unity.Collections | Editor / - | UNITY_INCLUDE_TESTS |
| Unity.Collections.CodeGen | Unity.Burst, Unity.Collections, Unity.Properties | Editor / - | - |
| Unity.Collections.Editor | Unity.Collections | Editor / - | - |
| Unity.Collections.PerformanceTests | Unity.Collections, Unity.PerformanceTesting, Unity.Burst, Unity.Jobs, UnityEngine.TestRunner, UnityEditor.TestRunner, Unity.Mathematics | all / iOS | UNITY_INCLUDE_TESTS |
| Unity.Collections.Tests | Unity.Collections, Unity.Burst, Unity.Mathematics, Unity.Collections.BurstCompatibilityGen | all / - | UNITY_INCLUDE_TESTS |
| Unity.Collections.Tests.Playmode | Unity.Entities, Unity.Entities.Hybrid, Unity.Entities.Tests, Unity.Collections, Unity.Burst, Unity.Jobs, Unity.Mathematics, Unity.Collections.BurstCompatibilityGen | all / - | UNITY_DOTS_DEBUG |

Unity base-class usage (source-derived): `ScriptableObject` x14, `MonoBehaviour` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 2:

| Attribute | File | Line |
|---|---|---|
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collections-2.7.1\package\Unity.Collections.Editor\CLILeakDetectionSwitcher.cs | 8 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collections-2.7.1\package\Unity.Collections.Editor\JobsMenu.cs | 14 |

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collections-2.7.1\package\Unity.Collections.Editor\CLILeakDetectionSwitcher.cs)

```csharp
[InitializeOnLoadMethod]
    static void SetLeakDetectionModeFromEnvironment()
    {
        var nativeLeakDetectionMode = Environment.GetEnvironmentVariable("UNITY_JOBS_NATIVE_LEAK_DETECTION_MODE");
        if (!string.IsNullOrEmpty(nativeLeakDetectionMode))
        {
            switch (nativeLeakDetectionMode)
            {
                case "0":
                    NativeLeakDetection.Mode = NativeLeakDetectionMode.Disabled;
                    break;
                case "1":
                    NativeLeakDetection.Mode = NativeLeakDetectionMode.Enabled;
                    break;
                case "2":
                    NativeLeakDetection.Mode = NativeLeakDetectionMode.EnabledWithStackTrace;
                    break;
                default:
                    Debug.LogWarning("The environment variable UNITY_JOBS_NATIVE_LEAK_DETECTION_MODE has an invalid value. Please use: 0 = Disabled, 1 = Enabled, 2 = EnabledWithStackTrace.");
                    break;
            }
            Debug.Log("Native leak detection mode: " + NativeLeakDetection.Mode);
        }
    }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 0 files
- IDisposable implementations in 9 files
- Event declarations: 0
- Registration/dispatch call sites: 61
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 33
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 1
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x220, `.cs` x172, `.tt` x13, `.asmdef` x8, `.md` x5, `.json` x3, `.png` x3, `(none)` x2, `.p7m` x1, `.txt` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.collections; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.collections@2; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)