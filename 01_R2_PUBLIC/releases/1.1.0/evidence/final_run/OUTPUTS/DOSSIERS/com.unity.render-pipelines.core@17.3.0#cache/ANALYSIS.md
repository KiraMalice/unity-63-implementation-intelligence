# Implementation Dossier — com.unity.render-pipelines.core 17.3.0

- Scope: `com.unity.render-pipelines.core@17.3.0#cache` (PackageCache/builtin)
- Evidence tier: **TIER_C** · Provenance: `EDITOR_DISTRIBUTED_SOURCE_VERIFIED`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 13 (computed_estimate, score 0.4000) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.render-pipelines.core` version `17.3.0`
- Display name: Scriptable Render Pipeline Core
- Description: SRP Core makes it easier to create or customize a Scriptable Render Pipeline (SRP). SRP Core contains reusable code, including boilerplate code for working with platform-specific graphics APIs, utility functions for common rendering operations, and  shader libraries. The code in SRP Core is use by the High Definition Render Pipeline (HDRP) and Universal Render Pipeline (URP). If you are creating a custom SRP from scratch or customizing a prebuilt SRP, using SRP Core will save you time.
- Unity version field: `6000.3`
- Dependencies declared: `com.unity.burst` 1.8.14, `com.unity.mathematics` 1.3.2, `com.unity.ugui` 2.0.0, `com.unity.collections` 2.4.3, `com.unity.modules.physics` 1.0.0, `com.unity.modules.terrain` 1.0.0, `com.unity.modules.jsonserialize` 1.0.0
- Source availability: 649 files · Samples: 345 in-scope files · Tests: 0 in-scope files · Docs: 122 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 630 · Types detected: 1768 · Namespaces: 33

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.RenderPipelines.Core.Editor | GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:2665a8d13d1b3f18800f46e256720795, GUID:d8b63aba1907145bea998dd612889d6b, GUID:4fd6538c1c56b409fb53fdf0183170ec, GUID:214c0945bb158c940aada223f3223ee8, GUID:e0cd26848372d4e5c891c569017e11f1 | Editor / - | - |
| Unity.Rendering.LightTransport.Editor | - | Editor / - | - |
| Unity.RenderPipelines.Core.Editor.Shared | GUID:3eae0364be2026648bf74846acb8a731 | Editor / - | - |
| Unity.RenderPipelines.Core.Runtime | GUID:75469ad4d38634e559750d17036d5f7c, GUID:d8b63aba1907145bea998dd612889d6b, GUID:e0cd26848372d4e5c891c569017e11f1, GUID:2665a8d13d1b3f18800f46e256720795 | all / - | - |
| Unity.RenderPipelines.GPUDriven.Runtime | GUID:e0cd26848372d4e5c891c569017e11f1, GUID:d8b63aba1907145bea998dd612889d6b, GUID:2665a8d13d1b3f18800f46e256720795, GUID:df380645f10b7bc4b97d4f5eb6303d95 | all / - | - |
| Unity.UnifiedRayTracing.Runtime | Unity.Mathematics, Unity.Collections, Unity.Burst, Unity.RenderPipelines.Core.Runtime | all / WebGL | - |
| Unity.RenderPipelines.Core.Runtime.Shared | GUID:df380645f10b7bc4b97d4f5eb6303d95 | all / - | - |
| Unity.RenderPipelines.Core.ShaderLibrary | - | all / - | - |
| Unity.RenderPipelines.Core.Editor.Tests | GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:3eae0364be2026648bf74846acb8a731, GUID:27619889b8ba8c24980f49ee34dbb44a, GUID:0acc523941302664db1f4e527237feb3, GUID:d8b63aba1907145bea998dd612889d6b, GUID:4fd6538c1c56b409fb53fdf0183170ec, GUID:e0cd26848372d4e5c891c569017e11f1, GUID:bf043f86dbf1bda4398ec83eebe40b8c, GUID:aa4a944c34c4c5449b84975fb1570dad | Editor / - | UNITY_INCLUDE_TESTS |
| Unity.UnifiedRayTracing.Editor.Tests | GUID:d8b63aba1907145bea998dd612889d6b, GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:214c0945bb158c940aada223f3223ee8 | Editor / - | UNITY_INCLUDE_TESTS |
| Unity.RenderPipelines.Core.Runtime.Tests | GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:27619889b8ba8c24980f49ee34dbb44a, GUID:0acc523941302664db1f4e527237feb3, GUID:4fd6538c1c56b409fb53fdf0183170ec | all / - | UNITY_INCLUDE_TESTS |

Unity base-class usage (source-derived): `MonoBehaviour` x33, `Editor` x23, `ScriptableObject` x20, `PropertyDrawer` x7, `EditorWindow` x3, `ScriptedImporter` x2, `CustomEditor` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 90:

| Attribute | File | Line |
|---|---|---|
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\ContextualMenuDispatcher.cs | 10 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\ContextualMenuDispatcher.cs | 11 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\ContextualMenuDispatcher.cs | 12 |
| InitializeOnLoadMethod | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\CoreRenderPipelinePreferences.cs | 20 |
| SettingsProvider | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\CoreRenderPipelinePreferences.cs | 39 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\FilterWindow.cs | 13 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\ProjectorEditor.cs | 6 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\SerializedPropertyExtension.cs | 39 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Analytics\BuildTargetAnalytic.cs | 58 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Analytics\VolumeProfileOverridesAnalytic.cs | 85 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\CommandBuffers\CommandBufferGenerator\CommandBufferGenerator.cs | 457 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\CustomRenderTexture\CustomRenderTextureMenuItem.cs | 7 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Debugging\DebugUIHandlerCanvasEditor.cs | 10 |
| DidReloadScripts | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Debugging\DebugWindow.cs | 79 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Debugging\DebugWindow.cs | 130 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Debugging\DebugWindow.cs | 138 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Debugging\UIFoldoutEditor.cs | 5 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\LightAnchorEditor.cs | 13 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolumeMenuItems.cs | 8 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolumeMenuItems.cs | 16 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolume\ProbeAdjustmentVolumeEditor.cs | 26 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolume\ProbeAdjustmentVolumeEditor.cs | 509 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolume\ProbeGIBaking.cs | 341 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolume\ProbeSubdivisionContext.cs | 15 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolume\ProbeVolumeBakingSetEditor.cs | 33 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolume\ProbeVolumeEditor.cs | 15 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolume\ProbeVolumeEditor.cs | 211 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Lighting\ProbeVolume\ProbeVolumesOptionsEditor.cs | 5 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\LookDev\Environment.cs | 148 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\LookDev\EnvironmentLibrary.cs | 120 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\LookDev\EnvironmentLibrary.cs | 182 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\LookDev\LookDev.cs | 77 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\LookDev\LookDev.cs | 80 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\PostProcessing\LensFlareComponentSRPEditor.cs | 13 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\PostProcessing\LensFlareDataSRPEditor.cs | 16 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\PostProcessing\LensFlareEditor.cs | 9 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\PostProcessing\LensFlareEditorUtils.cs | 34 |
| InitializeOnLoadMethod | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Properties\AdvancedPropertiesObserver.cs | 7 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\RenderGraph\RenderGraphViewer.cs | 210 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\SampleDependencyImportSystem\SampleDependencyImporter.cs | 28 |

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\ContextualMenuDispatcher.cs)

```csharp
[MenuItem("CONTEXT/ReflectionProbe/Remove Component")]
        [MenuItem("CONTEXT/Light/Remove Component")]
        [MenuItem("CONTEXT/Camera/Remove Component")]
        static void RemoveComponentWithAdditionalData(MenuCommand command)
        {
            RemoveComponentUtils.RemoveComponent(command.context as Component);
        }
```

### Excerpt — InitializeOnLoadMethod (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\CoreRenderPipelinePreferences.cs)

```csharp
[InitializeOnLoadMethod]
        static void InitPreferenceProviders()
        {
            foreach (var provider in TypeCache.GetTypesDerivedFrom<ICoreRenderPipelinePreferencesProvider>())
            {
                if (provider.GetConstructor(BindingFlags.Public | BindingFlags.Instance, null, Type.EmptyTypes, null) == null)
                    continue;
                s_Providers.Add(Activator.CreateInstance(provider) as ICoreRenderPipelinePreferencesProvider);
            }

            s_Providers.Sort((x, y) => GetDisplayInfoOrder(x.GetType()).CompareTo(GetDisplayInfoOrder(y.GetType())));
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Analytics\BuildTargetAnalytic.cs)

```csharp
[MenuItem("internal:Edit/Rendering/Analytics/Send BuildTargetAnalytic ", priority = 0)]
        static void SendAnalytic()
        {
            Analytic analytic = new Analytic();
            EditorAnalytics.SendAnalytic(analytic);
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.core@3424017a4ec3\Editor\Analytics\VolumeProfileOverridesAnalytic.cs)

```csharp
[MenuItem("internal:Edit/Rendering/Analytics/Send VolumeProfileOverridesAnalytic ", priority = 1)]
        static void SendAnalytic()
        {
            if (!TryGatherData(out var data, out var warning))
                Debug.Log(warning);

            data.ForEach(d => AnalyticsUtils.SendData(d));
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 16 files
- IDisposable implementations in 69 files
- Event declarations: 46
- Registration/dispatch call sites: 217
- Coroutine call sites: 6 · async/await sites: 21
- try/catch sites: 38
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 270
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 5
- File types in scope: `.meta` x1334, `.cs` x630, `.png` x271, `.hlsl` x145, `.prefab` x30, `.compute` x29, `.shader` x18, `.asset` x15, `.uss` x14, `.json` x12


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.render-pipelines.core; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.render-pipelines.core@3424017a4ec3
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)