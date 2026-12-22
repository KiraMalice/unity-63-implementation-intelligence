# Implementation Dossier — com.unity.pipeline 1.2.0

- Scope: `com.unity.pipeline@1.2.0#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 3 (baseline_ranked, score 0.5574) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.pipeline` version `1.2.0`
- Display name: Unity Pipeline
- Description: This package allows application (cli, agent or other) to connect to the editor or a running game and execute commands (build, run_tests, play/pause, methodreload)
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.modules.imgui` 1.0.0, `com.unity.modules.jsonserialize` 1.0.0, `com.unity.nuget.newtonsoft-json` 3.0.2, `com.unity.nuget.mono-cecil` 1.11.6, `com.unity.modules.uielements` 1.0.0, `com.unity.modules.screencapture` 1.0.0
- Source availability: 347 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 69 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 347 · Types detected: 654 · Namespaces: 46

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.Pipeline.CodeGen | - | Editor / - | - |
| Unity.Pipeline.Editor | Unity.Pipeline, Unity.Pipeline.Attributes, Unity.Pipeline.IlInterpreter, Unity.Nuget.Newtonsoft-Json, Unity.Pipeline.ScenePreview | Editor / - | - |
| Unity.Pipeline.Editor.Previews.Gltf | Unity.Pipeline.Editor, glTFast, glTFast.Export, Unity.Cloud.Gltfast, Unity.Cloud.Gltfast.Export | Editor / - | PIPELINE_GLTFAST |
| Unity.Pipeline | Unity.InputSystem, Unity.Pipeline.Attributes, Unity.Pipeline.IlInterpreter, UnityEngine.UI | all / - | UNITY_EDITOR || ENABLE_RUNTIME_PIPELINE_DEV || ENABLE_RUNTIME_PIPELINE, UNITY_EDITOR || UNITY_INCLUDE_INSTRUMENTATION || ENABLE_PROFILER || ENABLE_RUNTIME_PIPELINE, UNITY_EDITOR || ENABLE_RUNTIME_PIPELINE_DEV || !UNITY_INCLUDE_INSTRUMENTATION, UNITY_EDITOR || ENABLE_RUNTIME_PIPELINE_DEV || !ENABLE_PROFILER |
| Unity.Pipeline.Attributes | - | all / - | - |
| Unity.Pipeline.IlInterpreter | - | all / - | UNITY_EDITOR || ENABLE_RUNTIME_PIPELINE_DEV || ENABLE_RUNTIME_PIPELINE, UNITY_EDITOR || UNITY_INCLUDE_INSTRUMENTATION || ENABLE_PROFILER || ENABLE_RUNTIME_PIPELINE, UNITY_EDITOR || ENABLE_RUNTIME_PIPELINE_DEV || !UNITY_INCLUDE_INSTRUMENTATION, UNITY_EDITOR || ENABLE_RUNTIME_PIPELINE_DEV || !ENABLE_PROFILER |
| Unity.Pipeline.ScenePreview | - | all / - | UNITY_EDITOR || ENABLE_PIPELINE_SCENE_PREVIEW |

Unity base-class usage (source-derived): `ScriptableObject` x4, `ScriptedImporter` x3, `MonoBehaviour` x3, `Editor` x2



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 50:

| Attribute | File | Line |
|---|---|---|
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorDialogStateMirror.cs | 16 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorMethodReloadWatcher.cs | 35 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorMethodReloadWatcher.cs | 133 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineConfigEditor.cs | 20 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineSettingsProvider.cs | 33 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 22 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 26 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 141 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 149 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 152 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 158 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 200 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 206 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 770 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs | 784 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorProgressMirror.cs | 8 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\PipelineAnalytics.cs | 86 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\PushSigner.cs | 33 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\RuntimePipelineConfigEditor.cs | 27 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\RuntimePipelineSettingsProvider.cs | 24 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\ArtifactImporters\ArtifactImportUtility.cs | 27 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\MenuItemCommand.cs | 15 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\MenuItemCommand.cs | 114 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\MenuItemCommand.cs | 125 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\PlayModeScenarioCommands.cs | 161 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\RecompileCommand.cs | 41 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\WaitRegistry.cs | 530 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\Baking\LightingBakeCommands.cs | 17 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\Baking\NavMeshBakeCommands.cs | 20 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\Baking\OcclusionBakeCommands.cs | 18 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\Build\BuildCommand.cs | 23 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\Build\BuildProfileCommands.cs | 929 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\Build\SwitchBuildTargetCommand.cs | 17 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\Memory\MemorySnapshotCommands.cs | 22 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\PackageManager\PackageManagerCommand.cs | 22 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\Profiling\ProfilerRecordCommands.cs | 23 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\ProjectAudit\ProjectAuditCommands.cs | 42 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Console\EditorConsoleCaptureBootstrap.cs | 12 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Console\EditorConsoleCaptureBootstrap.cs | 25 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Console\EditorConsoleGroundTruth.cs | 37 |

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\EditorPipelineStartup.cs)

```csharp
[MenuItem("Window/Pipeline/Start Server", priority = MenuPriority)]
        private static void MenuStartServer()
        {
            StartServer();
            if (!IsServerRunning)
                PipelineLog.Warning("Pipeline Server failed to start");
        }
```

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\PipelineAnalytics.cs)

```csharp
[InitializeOnLoadMethod]
        static void CollectEvalDetailsWithAnalytics() => EvalAnalyticsDetails.IsCollecting = CollectsEvalDetails;

        /// <summary>
        /// The last events the reporter handed to Unity's analytics while recording, newest last,
        /// whether or not the user's analytics settings then let them through. Held in memory, so a
        /// domain reload empties it.
        /// </summary>
        internal static IReadOnlyList<SentEvent> RecentEvents
        {
            get
            {
                lock (s_RecentEvents)
                    return s_RecentEvents.ToArray();
            }
        }
```

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\ArtifactImporters\ArtifactImportUtility.cs)

```csharp
[InitializeOnLoadMethod]
        static void RegisterFailedDependency()
        {
            try
            {
                var value = SessionState.GetString(FailedValueSessionKey, "");
                if (value.Length == 0)
                {
                    value = Guid.NewGuid().ToString("N");
                    SessionState.SetString(FailedValueSessionKey, value);
                }
                AssetDatabase.RegisterCustomDependency(FailedDependency, Hash128.Compute(value));
            }
            catch (Exception e)
            {
                PipelineLog.Warning($"[ArtifactImportUtility] RegisterCustomDependency failed: {e.GetType().Name}: {e.Message}. Failed artifacts may be reused by other Editors.");
            }
        }
```

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.pipeline-1.2.0\package\Editor\Commands\PlayModeScenarioCommands.cs)

```csharp
[InitializeOnLoadMethod]
        static void RearmScenarioWatcherAfterReload()
        {
            if (PipelineServerStartup.IsScenarioLaunchPending)
                WatchScenario();
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 5 files
- IDisposable implementations in 10 files
- Event declarations: 3
- Registration/dispatch call sites: 129
- Coroutine call sites: 1 · async/await sites: 290
- try/catch sites: 485
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 305
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x429, `.cs` x347, `.md` x8, `.asmdef` x7, `.dll` x6, `(none)` x3, `.json` x3, `.p7m` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.pipeline; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.pipeline@1; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)