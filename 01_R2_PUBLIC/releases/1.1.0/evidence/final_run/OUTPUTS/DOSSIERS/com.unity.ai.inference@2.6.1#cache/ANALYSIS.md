# Implementation Dossier — com.unity.ai.inference 2.6.1

- Scope: `com.unity.ai.inference@2.6.1#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 5 (baseline_ranked, score 0.4017) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.ai.inference` version `2.6.1`
- Display name: Sentis
- Description: Sentis is a neural network inference library. It enables you to import trained neural network models, connect the network inputs and outputs to your game code, and then run them locally in your end-user app. Use cases include capabilities like natural language processing, object recognition, automated game opponents, sensor data classification, and many more.

Sentis automatically optimizes your network for real-time use to speed up inference. It also allows you to tune your implementation further with tools like frame slicing, quantization, and custom backend (i.e. compute type) dispatching.

- Unity version field: `6000.0`
- Dependencies declared: `com.unity.burst` 1.8.17, `com.unity.collections` 2.4.3, `com.unity.modules.imageconversion` 1.0.0, `com.unity.dt.app-ui` 1.3.6, `com.unity.nuget.newtonsoft-json` 3.2.1
- Source availability: 1033 files · Samples: 113 in-scope files · Tests: 0 in-scope files · Docs: 64 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 1009 · Types detected: 2100 · Namespaces: 93

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.InferenceEngine.Editor | Unity.InferenceEngine, Unity.InferenceEngine.Editor.Visualizer, Unity.Mathematics, Unity.InferenceEngine.ONNX.Editor, Unity.Collections | Editor / - | - |
| Unity.InferenceEngine.ONNX.Editor | Unity.InferenceEngine | Editor / - | - |
| Unity.InferenceEngine.Editor.Visualizer | GUID:f7f0a4632d0b84de8be655e00d1f0bcb, GUID:d8b63aba1907145bea998dd612889d6b, GUID:2665a8d13d1b3f18800f46e256720795, GUID:e0cd26848372d4e5c891c569017e11f1, GUID:63a57c8b658089e49a173b0f0c4870a7, GUID:2f101f87087d58f4ba92ca00188e763d, GUID:710bb277e6ff49ed91ba164465e106ef | Editor / - | - |
| Unity.InferenceEngine | Unity.Burst, Unity.Mathematics, Unity.Collections | all / - | - |
| Unity.InferenceEngine.iOSBLAS | Unity.InferenceEngine | Editor/iOS / - | - |
| Unity.InferenceEngine.MacBLAS | Unity.InferenceEngine | Editor/macOSStandalone / - | - |
| Unity.InferenceEngine.Tokenization | - | all / - | - |
| Unity.InferenceEngine.Microsoft.Msagl | - | Editor / - | - |

Unity base-class usage (source-derived): `ScriptableObject` x3, `Editor` x1, `ScriptedImporter` x1, `AssetPostprocessor` x1, `SettingsProvider` x1, `EditorWindow` x1, `MonoBehaviour` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 13:

| Attribute | File | Line |
|---|---|---|
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Editor\ModelAssetEditor.cs | 11 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Editor\Analytics\AnalyticsDefineManager.cs | 24 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Editor\LiteRT\LiteRTModelImporterEditor.cs | 9 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Editor\ONNX\ONNXModelImporterEditor.cs | 10 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Editor\Sentis\SentisModelImporterEditor.cs | 10 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Editor\Torch\TorchModelImporterEditor.cs | 7 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Editor\Visualizer\Editor\ModelVisualizerSettingsProvider.cs | 58 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Runtime\Core\Random.cs | 20 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Runtime\Core\Backends\CPU\BurstCPU.Backend.cs | 22 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Runtime\Core\Backends\CPU\BurstTensorData.cs | 21 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Runtime\Core\Backends\GPUCompute\ComputeInfo.cs | 42 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Runtime\Core\Backends\GPUCompute\ComputeTensorData.cs | 59 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Runtime\Core\Internals\Debug.cs | 45 |

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.inference-2.6.1\package\Editor\Analytics\AnalyticsDefineManager.cs)

```csharp
[InitializeOnLoadMethod]
        static void Initialize()
        {
            var group = EditorUserBuildSettings.selectedBuildTargetGroup;
            var target = NamedBuildTarget.FromBuildTargetGroup(group);
            var defineStr = PlayerSettings.GetScriptingDefineSymbols(target);
            var defines = new HashSet<string>(defineStr.Split(';').Where(s => !string.IsNullOrWhiteSpace(s)));

            // CI injects FORCE_SENTIS_ANALYTICS into ProjectSettings.asset before Unity starts.
            // When detected, ensure SENTIS_ANALYTICS_ENABLED is also set and skip removal logic.
            if (defines.Contains(k_ForceAnalyticsDefine))
            {
                if (defines.Add(k_AnalyticsDefine))
                {
                    var newDefineStr = string.Join(";", defines);
                    PlayerSettings.SetScriptingDefineSymbols(target, newDefineStr);
                }
                return;
            }

#if FORCE_SENTIS_ANALYTICS
            // Compile-time check: FORCE_SENTIS_ANALYTICS present at compile time (CI or manual dev setup)
            var shouldEnable = true;
#elif UNITY_2023_2_OR_NEWER && ENABLE_CLOUD_SERVICES_ANALYTICS
            // Both compile-time conditions met, check user's editor analytics preference
            var shouldEnable = EditorAnalytics.enabled;
#else
            var shouldEnable = false;
#endif

// ... truncated ...
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 16 files
- IDisposable implementations in 22 files
- Event declarations: 27
- Registration/dispatch call sites: 85
- Coroutine call sites: 0 · async/await sites: 23
- try/catch sites: 50
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 14
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x1294, `.cs` x1009, `.shader` x65, `.compute` x42, `.uss` x9, `.asmdef` x8, `.cginc` x6, `.md` x4, `.docx` x4, `.png` x3


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.ai.inference; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.ai.inference@2; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)