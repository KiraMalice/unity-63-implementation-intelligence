# Implementation Dossier — com.unity.test-framework.performance 3.5.0

- Scope: `com.unity.test-framework.performance@3.5.0#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 73 (computed_estimate, score 0.1500) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.test-framework.performance` version `3.5.0`
- Display name: Performance testing API
- Description: Package that extends Unity Test Framework package. Adds performance testing capabilities and collects configuration metadata.
- Unity version field: `2020.3`
- Dependencies declared: `com.unity.test-framework` 1.1.33, `com.unity.modules.jsonserialize` 1.0.0
- Source availability: 50 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 21 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 50 · Types detected: 57 · Namespaces: 9

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.PerformanceTesting.Editor | Unity.PerformanceTesting, UnityEngine.TestRunner, UnityEditor.TestRunner | Editor / - | UNITY_TESTS_FRAMEWORK |
| Unity.PerformanceTesting | UnityEngine.TestRunner, com.unity.test.metadata-manager | all / - | UNITY_TESTS_FRAMEWORK |

Unity base-class usage (source-derived): `MonoBehaviour` x3, `ScriptableObject` x2, `EditorWindow` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 5:

| Attribute | File | Line |
|---|---|---|
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.test-framework.performance-3.5.0\package\Editor\TestRunnerInitializer.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.test-framework.performance-3.5.0\package\Editor\TestReportGraph\TestReportWindow.cs | 125 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.test-framework.performance-3.5.0\package\Runtime\PerformanceTest.cs | 269 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.test-framework.performance-3.5.0\package\Runtime\PlayerCallbacks.cs | 20 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.test-framework.performance-3.5.0\package\Runtime\Data\RunSettings.cs | 27 |

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.test-framework.performance-3.5.0\package\Editor\TestReportGraph\TestReportWindow.cs)

```csharp
[MenuItem("Window/General/Performance Test Report", false, priority = 202)]
        private static void Init()
        {
            var window = GetWindow<TestReportWindow>("Test Report");
            window.minSize = new Vector2(640, 480);
            window.position.size.Set(s_windowWidth, s_windowHeight);
            window.Show();
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 1 files
- IDisposable implementations in 4 files
- Event declarations: 1
- Registration/dispatch call sites: 1
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 8
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 2
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x67, `.cs` x50, `.md` x3, `.json` x2, `.asmdef` x2, `.p7m` x1, `(none)` x1, `.shader` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.test-framework.performance; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.test-framework.performance@3; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.test-framework.performance-3.5.0/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)