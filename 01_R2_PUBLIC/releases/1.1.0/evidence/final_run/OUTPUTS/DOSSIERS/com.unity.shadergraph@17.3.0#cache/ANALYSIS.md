# Implementation Dossier — com.unity.shadergraph 17.3.0

- Scope: `com.unity.shadergraph@17.3.0#cache` (PackageCache/builtin)
- Evidence tier: **TIER_C** · Provenance: `EDITOR_DISTRIBUTED_SOURCE_VERIFIED`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 15 (computed_estimate, score 0.4000) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.shadergraph` version `17.3.0`
- Display name: Shader Graph
- Description: The Shader Graph package adds a visual Shader editing tool to Unity. You can use this tool to create Shaders in a visual way instead of writing code. Specific render pipelines can implement specific graph features. Currently, both the High Definition Rendering Pipeline and the Universal Rendering Pipeline support Shader Graph.
- Unity version field: `6000.3`
- Dependencies declared: `com.unity.render-pipelines.core` 17.3.0, `com.unity.searcher` 4.9.5
- Source availability: 770 files · Samples: 2021 in-scope files · Tests: 0 in-scope files · Docs: 647 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 744 · Types detected: 1224 · Namespaces: 27

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.ShaderGraph.Editor | GUID:a2b0e253c44e0427f9c718f9e5c1c7e3, GUID:ade7125e800904674ba0c115208f7ed5, GUID:4988cf9794f41d64c884876ab6574b89, GUID:df380645f10b7bc4b97d4f5eb6303d95, GUID:3eae0364be2026648bf74846acb8a731 | Editor / - | - |
| Unity.ShaderGraph.Utilities | - | Editor / - | - |
| Unity.RenderPipelines.ShaderGraph.ShaderGraphLibrary | - | all / - | - |
| Unity.ShaderGraph.Editor.Tests | GUID:be0903cd8e1546f498710afdc59db5eb, GUID:27619889b8ba8c24980f49ee34dbb44a, GUID:0acc523941302664db1f4e527237feb3 | Editor / - | UNITY_INCLUDE_TESTS |

Unity base-class usage (source-derived): `ScriptableObject` x11, `AssetPostprocessor` x3, `Editor` x2, `ScriptedImporter` x2, `SettingsProvider` x1, `EditorWindow` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 18:

| Attribute | File | Line |
|---|---|---|
| SettingsProvider | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\ShaderGraphPreferences.cs | 140 |
| SettingsProvider | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\ShaderGraphProjectSettings.cs | 149 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\AssetCallbacks\CreateShaderGraph.cs | 11 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\AssetCallbacks\CreateShaderGraph.cs | 17 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\AssetCallbacks\CreateShaderSubGraph.cs | 10 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Data\Nodes\NodeClassCache.cs | 9 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Drawing\Colors\ShaderGraphHeatmapValues.cs | 65 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Drawing\Colors\ShaderGraphHeatmapValues.cs | 83 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Drawing\Inspector\ShaderGraphHeatmapValuesEditor.cs | 12 |
| InitializeOnLoadMethod | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Generation\Targets\BuiltIn\Editor\AssetPostProcessors\MaterialPostprocessor.cs | 48 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Generation\Targets\BuiltIn\Editor\AssetPostProcessors\ShaderGraphMaterialsUpdater.cs | 11 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Generation\Targets\BuiltIn\Editor\ShaderGraph\AssetCallbacks\CreateLitShaderGraph.cs | 9 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Generation\Targets\BuiltIn\Editor\ShaderGraph\AssetCallbacks\CreateUnlitShaderGraph.cs | 9 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Generation\Targets\Canvas\AssetCallbacks\CreateCanvasShadergraph.cs | 9 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Generation\Targets\CustomRenderTexture\CreateCustomRenderTextureShaderGraph.cs | 9 |
| InitializeOnLoadMethod | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Importers\RenderPipelineChangedCallback.cs | 10 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Importers\ShaderGraphImporterEditor.cs | 18 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Importers\ShaderSubGraphImporterEditor.cs | 12 |

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\AssetCallbacks\CreateShaderGraph.cs)

```csharp
[MenuItem("Assets/Create/Shader Graph/Blank Shader Graph", priority = CoreUtils.Sections.section1 + CoreUtils.Priorities.assetsCreateShaderMenuPriority)]
        public static void CreateBlankShaderGraph()
        {
            CreateFromTemplate(null, string.Empty);
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\AssetCallbacks\CreateShaderSubGraph.cs)

```csharp
[MenuItem("Assets/Create/Shader Graph/Sub Graph", priority = CoreUtils.Sections.section1 + CoreUtils.Priorities.assetsCreateShaderMenuPriority + 1)]
        public static void CreateMaterialSubGraph()
        {
            ProjectWindowUtil.StartNameEditingIfProjectWindowExists(0, CreateInstance<CreateShaderSubGraph>(),
                string.Format("New Shader Sub Graph.{0}", ShaderSubGraphImporter.Extension), ShaderSubGraphImporter.GetIcon(), null);
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Drawing\Colors\ShaderGraphHeatmapValues.cs)

```csharp
[MenuItem("Assets/Create/Shader Graph/Custom Heatmap Values/Heatmap with Default Values", priority = CoreUtils.Sections.section4)]
        static void CreateFromPackageDefaults()
        {
            var packageDefaults = GetPackageDefault();
            var asset = CreateInstance<ShaderGraphHeatmapValues>();

            asset.m_Colors = new Color[packageDefaults.m_Colors.Length];
            Array.Copy(packageDefaults.m_Colors, asset.m_Colors, packageDefaults.m_Colors.Length);

            asset.m_Nodes.Entries.Clear();
            asset.m_Nodes.Entries.AddRange(packageDefaults.m_Nodes.Entries);

            asset.m_Subgraphs.Entries.Clear();
            asset.m_Subgraphs.Entries.AddRange(packageDefaults.m_Subgraphs.Entries);

            ProjectWindowUtil.CreateAsset(asset, "New Shader Graph Heatmap Values.asset");
        }
```

### Excerpt — InitializeOnLoadMethod (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.shadergraph@d526115bb944\Editor\Generation\Targets\BuiltIn\Editor\AssetPostProcessors\MaterialPostprocessor.cs)

```csharp
[InitializeOnLoadMethod]
        static void RegisterUpgraderReimport()
        {
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 1 files
- IDisposable implementations in 16 files
- Event declarations: 1
- Registration/dispatch call sites: 307
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 40
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 162
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x1126, `.cs` x744, `.hlsl` x67, `.uss` x52, `.png` x48, `.shadersubgraph` x42, `.shadergraph` x13, `.uxml` x12, `.template` x6, `.asmdef` x4


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.shadergraph; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.shadergraph@d526115bb944
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)