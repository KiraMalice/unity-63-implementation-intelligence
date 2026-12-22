# Implementation Dossier — com.unity.render-pipelines.universal 17.3.0

- Scope: `com.unity.render-pipelines.universal@17.3.0#cache` (PackageCache/builtin)
- Evidence tier: **TIER_C** · Provenance: `EDITOR_DISTRIBUTED_SOURCE_VERIFIED`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 14 (computed_estimate, score 0.4000) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.render-pipelines.universal` version `17.3.0`
- Display name: Universal Render Pipeline
- Description: The Universal Render Pipeline (URP) is a prebuilt Scriptable Render Pipeline, made by Unity. URP provides artist-friendly workflows that let you quickly and easily create optimized graphics across a range of platforms, from mobile to high-end consoles and PCs.
- Unity version field: `6000.3`
- Dependencies declared: `com.unity.render-pipelines.core` 17.3.0, `com.unity.shadergraph` 17.3.0, `com.unity.render-pipelines.universal-config` 17.0.3
- Source availability: 539 files · Samples: 602 in-scope files · Tests: 0 in-scope files · Docs: 11 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 510 · Types detected: 1371 · Namespaces: 28

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.RenderPipelines.Universal.Editor | GUID:15fc0a57446b3144c949da3e2b9737a9, GUID:d60799ab2a985554ea1a39cd38695018, GUID:a35efad8797223d499f8c68b1f545dbc, GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:69257879134bba646869b21467b3338d, GUID:3eae0364be2026648bf74846acb8a731, GUID:2a69708d171a17043a9d0ad45f205cfe, GUID:be0903cd8e1546f498710afdc59db5eb, GUID:b75d3cd3037d383a8d1e2f9a26d73d8a, GUID:329b4ccd385744985bf3f83cfd77dfe7, GUID:9604b18aafdbc9346bceb5e19ac9c746, GUID:f9fe0089ec81f4079af78eb2287a6163, GUID:116a4d4dbf5c04973bbf517077a062a1, GUID:e40ba710768534012815d3193fa296cb, GUID:516a5277b8c3b4f4c8cc86b77b1591ff, GUID:4fd6538c1c56b409fb53fdf0183170ec, GUID:41524c21c95e5fe4dbc5b48bd21995a4, GUID:24bbfa70f4a5840c3ab7da95e6835815 | Editor / - | - |
| Unity.RenderPipelines.Universal.2D.Editor.Overrides | GUID:15fc0a57446b3144c949da3e2b9737a9, GUID:d60799ab2a985554ea1a39cd38695018, GUID:a35efad8797223d499f8c68b1f545dbc, GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:69257879134bba646869b21467b3338d, GUID:3eae0364be2026648bf74846acb8a731, GUID:2a69708d171a17043a9d0ad45f205cfe, GUID:be0903cd8e1546f498710afdc59db5eb, GUID:b75d3cd3037d383a8d1e2f9a26d73d8a, GUID:329b4ccd385744985bf3f83cfd77dfe7, GUID:9604b18aafdbc9346bceb5e19ac9c746, GUID:f9fe0089ec81f4079af78eb2287a6163, GUID:116a4d4dbf5c04973bbf517077a062a1, GUID:e40ba710768534012815d3193fa296cb, GUID:516a5277b8c3b4f4c8cc86b77b1591ff, GUID:4fd6538c1c56b409fb53fdf0183170ec, GUID:41524c21c95e5fe4dbc5b48bd21995a4 | Editor / - | - |
| PPv2URPConverters | GUID:c579267770062bf448e75eb160330b7f, GUID:a35efad8797223d499f8c68b1f545dbc, GUID:15fc0a57446b3144c949da3e2b9737a9, GUID:d60799ab2a985554ea1a39cd38695018, GUID:3eae0364be2026648bf74846acb8a731, GUID:df380645f10b7bc4b97d4f5eb6303d95 | Editor / - | - |
| Unity.RenderPipelines.Universal.Runtime | GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:69257879134bba646869b21467b3338d, GUID:ab67fb10353d84448ac887a7367cbda8, GUID:7dbf32976982c98448af054f2512cb79, GUID:d8b63aba1907145bea998dd612889d6b, GUID:2665a8d13d1b3f18800f46e256720795, GUID:4fd6538c1c56b409fb53fdf0183170ec, GUID:86bc95e6fdb13ff43aa04316542905ae, GUID:d04eb9c554ad44ceab303cecf0c0cf82, GUID:214c0945bb158c940aada223f3223ee8, GUID:c49c619b6af2be941af9bcbca2641964 | all / - | - |
| Unity.RenderPipelines.Universal.2D.Runtime | GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:d8b63aba1907145bea998dd612889d6b, GUID:15fc0a57446b3144c949da3e2b9737a9, GUID:ab67fb10353d84448ac887a7367cbda8, GUID:41524c21c95e5fe4dbc5b48bd21995a4, GUID:caccfbdb442cdc64fa722b4c5585521f, GUID:2665a8d13d1b3f18800f46e256720795, RenderAs2DModule | all / - | - |
| Unity.RenderPipeline.Universal.ShaderLibrary | GUID:df380645f10b7bc4b97d4f5eb6303d95 | all / - | - |
| Unity.RenderPipelines.Universal.Shaders | - | all / - | - |
| Unity.RenderPipelines.Universal.Editor.Tests | GUID:15fc0a57446b3144c949da3e2b9737a9, GUID:c579267770062bf448e75eb160330b7f, GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:27619889b8ba8c24980f49ee34dbb44a, GUID:0acc523941302664db1f4e527237feb3, GUID:516a5277b8c3b4f4c8cc86b77b1591ff, GUID:d8b63aba1907145bea998dd612889d6b, GUID:6e5480588ffa37d4f82fe96c45e8ce9c, GUID:3eae0364be2026648bf74846acb8a731, GUID:be0903cd8e1546f498710afdc59db5eb | Editor / - | UNITY_INCLUDE_TESTS |
| Unity.RenderPipelines.Universal.Runtime.Tests | GUID:15fc0a57446b3144c949da3e2b9737a9, GUID:27619889b8ba8c24980f49ee34dbb44a, GUID:0acc523941302664db1f4e527237feb3, GUID:516a5277b8c3b4f4c8cc86b77b1591ff, GUID:d8b63aba1907145bea998dd612889d6b, GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:41524c21c95e5fe4dbc5b48bd21995a4 | all / - | UNITY_INCLUDE_TESTS |

Unity base-class usage (source-derived): `MonoBehaviour` x26, `Editor` x19, `AssetPostprocessor` x11, `ScriptableObject` x10, `PropertyDrawer` x4, `EditorWindow` x2



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 92:

| Attribute | File | Line |
|---|---|---|
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\ContextualMenuDispatcher.cs | 7 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\ContextualMenuDispatcher.cs | 8 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\PostProcessDataEditor.cs | 10 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\ScriptableRendererDataEditor.cs | 15 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\UniversalAdditionalCameraDataEditor.cs | 7 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\UniversalAdditionalLightDataEditor.cs | 10 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\UniversalRendererDataEditor.cs | 12 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\UniversalRenderPipelineAssetEditor.cs | 12 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\UniversalRenderPipelineLightEditor.cs | 8 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\UniversalRenderPipelineVolumeComponentEditor.cs | 29 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\CinemachineUniversalPixelPerfectEditor.cs | 3 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\CompositeShadowCaster2DEditor.cs | 6 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\GameObjectCreation.cs | 13 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Light2DEditor.cs | 13 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\PixelPerfectCameraEditor.cs | 8 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DAnalytics.cs | 92 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DDataEditor.cs | 6 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 127 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 133 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 139 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 145 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 151 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 157 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 164 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 170 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 176 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 177 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 178 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 179 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 180 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 181 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 182 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 183 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 199 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs | 206 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\LightBatchingDebugger\LightBatchingDebugger.cs | 24 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Overrides\MeshEditor2DURP.cs | 9 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Overrides\SkinnedMeshEditor2DURP.cs | 9 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Overrides\SortingGroupEditor2DURP.cs | 7 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\ShaderGraph\AssetCallbacks\CreateSpriteCustomLitShaderGraph.cs | 9 |

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\ContextualMenuDispatcher.cs)

```csharp
[MenuItem("CONTEXT/UniversalAdditionalCameraData/Remove Component")]
        [MenuItem("CONTEXT/UniversalAdditionalLightData/Remove Component")]
        static void RemoveComponent(MenuCommand command)
        {
            RemoveAdditionalDataUtils.RemoveAdditionalData(command);
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\GameObjectCreation.cs)

```csharp
[MenuItem("GameObject/2D Object/Pixel Perfect Camera (URP)", priority = k_PixelPerfectCameraGameObjectMenuPriority)]
        static void GameObjectCreatePixelPerfectCamera(MenuCommand menuCommand)
        {
            var go = CreateGameObject("Pixel Perfect Camera", menuCommand, new[] { typeof(PixelPerfectCamera) });
            go.GetComponent<PixelPerfectCamera>().gridSnapping = PixelPerfectCamera.GridSnapping.PixelSnapping;
            go.GetComponent<Camera>().orthographic = true;
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\Renderer2DMenus.cs)

```csharp
[MenuItem("GameObject/Light/Freeform Light 2D/Square", priority = CoreUtils.Sections.section3 + CoreUtils.Priorities.gameObjectMenuPriority + 4)]
        static void CreateSquareFreeformLight2D(MenuCommand menuCommand)
        {
            CreateLight(menuCommand, Light2D.LightType.Freeform);
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.render-pipelines.universal@029be7ffa662\Editor\2D\LightBatchingDebugger\LightBatchingDebugger.cs)

```csharp
[MenuItem("Window/2D/Light Batching Debugger")]
        public static void ShowExample()
        {
            // Open Game View
            EditorApplication.ExecuteMenuItem("Window/General/Game");

            LightBatchingDebugger wnd = GetWindow<LightBatchingDebugger>();
            wnd.titleContent = new GUIContent("Light Batching Debugger");
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 4 files
- IDisposable implementations in 20 files
- Event declarations: 15
- Registration/dispatch call sites: 30
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 19
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 194
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 2
- File types in scope: `.meta` x1158, `.cs` x510, `.hlsl` x189, `.png` x84, `.shader` x79, `.template` x50, `.mat` x21, `.shadergraph` x20, `.compute` x13, `.asset` x10


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.render-pipelines.universal; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.render-pipelines.universal@029be7ffa662
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)