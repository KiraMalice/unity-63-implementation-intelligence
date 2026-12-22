# Implementation Dossier — com.unity.visualscripting 1.9.12

- Scope: `com.unity.visualscripting@1.9.12#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 7 (baseline_ranked, score 0.3346) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.visualscripting` version `1.9.12`
- Display name: Visual Scripting
- Description: Visual scripting is a workflow that uses visual, node-based graphs to design behaviors rather than write lines of C# script.

Enabling artists, designers and programmers alike, visual scripting can be used to design final logic, quickly create prototypes, iterate on gameplay and create custom nodes to help streamline collaboration.

Visual scripting is compatible with third-party APIs, including most packages, assets and custom libraries.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.ugui` 2.0.0, `com.unity.modules.jsonserialize` 1.0.0
- Source availability: 1583 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 386 docs; 2 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 1583 · Types detected: 1902 · Namespaces: 14

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.VisualScripting.DocCodeExamples | Unity.VisualScripting.Core, Unity.VisualScripting.Tests.Editor, Unity.VisualScripting.Flow | all / - | - |
| Unity.VisualScripting.SettingsProvider.Editor | Unity.VisualScripting.Core, Unity.VisualScripting.Core.Editor, Unity.VisualScripting.Flow, Unity.VisualScripting.Flow.Editor, Unity.VisualScripting.State | Editor / - | - |
| Unity.VisualScripting.Core.Editor | Unity.VisualScripting.Core | Editor / - | - |
| Unity.VisualScripting.Flow.Editor | Unity.VisualScripting.Core, Unity.VisualScripting.Core.Editor, Unity.VisualScripting.Flow, Unity.InputSystem | Editor / - | - |
| Unity.VisualScripting.Shared.Editor | Unity.VisualScripting.Core.Editor, Unity.VisualScripting.Flow.Editor, Unity.VisualScripting.State.Editor, Unity.VisualScripting.Core, Unity.VisualScripting.Flow, Unity.VisualScripting.State | Editor / - | - |
| Unity.VisualScripting.State.Editor | Unity.VisualScripting.Core, Unity.VisualScripting.Flow, Unity.VisualScripting.State, Unity.VisualScripting.Core.Editor, Unity.VisualScripting.Flow.Editor | Editor / - | - |
| Unity.VisualScripting.Core | Unity.InputSystem | all / - | - |
| Unity.VisualScripting.Flow | Unity.VisualScripting.Core, Unity.InputSystem | all / - | - |
| Unity.VisualScripting.State | Unity.VisualScripting.Core, Unity.VisualScripting.Flow | all / - | - |

Unity base-class usage (source-derived): `MonoBehaviour` x10, `EditorWindow` x8, `Editor` x4, `SettingsProvider` x2, `ScriptableObject` x2



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 48:

| Attribute | File | Line |
|---|---|---|
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\SettingsProvider\EditorPreferencesProvider.cs | 7 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\SettingsProvider\ProjectSettingsProvider.cs | 7 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\AssetBundleCreator.cs | 11 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\BoltProduct.cs | 66 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Inspection\Root\LudiqBehaviourEditor.cs | 5 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Inspection\Root\LudiqScriptableObjectEditor.cs | 5 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Interface\Annotations\AnnotationDisabler.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Platforms\AotPreBuilder.cs | 61 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Plugins\PluginConfiguration.cs | 250 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Plugins\PluginConfiguration.cs | 261 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Plugins\PluginConfiguration.cs | 288 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\DefineUtility.cs | 93 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\EditorApplicationUtility.cs | 84 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\EditorSerializationUtility.cs | 16 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\IconExportUtility.cs | 12 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\IconExportUtility.cs | 41 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\IconExportUtility.cs | 91 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\ProgressUtility.cs | 38 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\ScriptReferenceResolver.cs | 89 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\ScriptReferenceResolver.cs | 108 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\ScriptReferenceResolver.cs | 127 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Utilities\VSUsageUtility.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Variables\EditorVariablesUtility.cs | 105 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Flow\FlowGraphUnitUISample.cs | 12 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Flow\Events\GlobalMessageListenerEditor.cs | 5 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Flow\Events\MessageListenerEditor.cs | 5 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Shared\EmptyGraphWindow.cs | 133 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\EditorBinding\EditorTimeBinding.cs | 23 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Ensure\Ensure.cs | 21 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Listeners\MessageListener.cs | 55 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Profiling\ProfilingUtility.cs | 16 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Reflection\Optimization\OptimizedReflection.cs | 57 |
| ContextMenu | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Serialization\DictionaryAsset.cs | 113 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Unity\SceneSingleton.cs | 213 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Unity\Singleton.cs | 177 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Utilities\Recursion.cs | 146 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Utilities\RuntimeVSUsageUtility.cs | 7 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Variables\ApplicationVariables.cs | 60 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Variables\SavedVariables.cs | 188 |
| ContextMenu | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Runtime\VisualScripting.Core\Variables\Variables.cs | 196 |

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\AssetBundleCreator.cs)

```csharp
[MenuItem("Tools/Visual Scripting/Internal/Build Asset Bundle")]
    private static void BuildAssetBundle()
    {
        BuildPipeline.BuildAssetBundles("Assets/", BuildAssetBundleOptions.None,
            BuildTarget.StandaloneOSX);
    }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\BoltProduct.cs)

```csharp
[MenuItem("Tools/Bolt/Internal/Export Release Asset Package...", priority = DeveloperToolsMenuPriority + 102)]
#endif
        private static void ExportReleasePackage()
        {
            if (!PrepareForRelease())
            {
                return;
            }

            var exportPath = EditorUtility.SaveFilePanel("Export Release Package",
                Environment.GetFolderPath(Environment.SpecialFolder.Desktop),
                "Bolt_" + instance.version.ToString().Replace(".", "_").Replace(" ", "_"),
                "unitypackage");

            if (exportPath == null)
            {
                return;
            }

            var packageDirectory = Path.GetDirectoryName(exportPath);

            var paths = new List<string>()
            {
                PathUtility.GetPackageRootPath()
            };

#if UNITY_6000_6_OR_NEWER
            Package.Export(new ExportPackageParameters(
                paths.ToArray(),
                exportPath,
// ... truncated ...
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Interface\Annotations\AnnotationDisabler.cs)

```csharp
[MenuItem("Tools/Bolt/Internal/Disable Gizmos", priority = LudiqProduct.DeveloperToolsMenuPriority + 502)]
#endif
        public static void DisableGizmos()
        {
            foreach (var type in Codebase.types.Where(type => type.HasAttribute<DisableAnnotationAttribute>()))
            {
                var attribute = type.GetAttribute<DisableAnnotationAttribute>();

                var annotation = AnnotationUtility.GetAnnotation(type);

                if (annotation != null)
                {
                    annotation.iconEnabled = !attribute.disableIcon;
                    annotation.gizmoEnabled = !attribute.disableGizmo;
                }
            }
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.visualscripting-1.9.12\package\Editor\VisualScripting.Core\Platforms\AotPreBuilder.cs)

```csharp
[MenuItem("internal:Visual Scripting/Run AOT Pre-Build", priority = LudiqProduct.DeveloperToolsMenuPriority + 1001)]
        public static void GenerateFromInternalMenu()
        {
            if (instance == null)
            {
                instance = new AotPreBuilder();
            }

            instance.GenerateAotStubs();
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 26 files
- IDisposable implementations in 19 files
- Event declarations: 64
- Registration/dispatch call sites: 62
- Coroutine call sites: 3 · async/await sites: 0
- try/catch sites: 314
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 64
- CreateAssetMenu hooks: 2
- SerializeReference hooks: 0
- File types in scope: `.meta` x1845, `.cs` x1583, `.png` x12, `.asmdef` x9, `.afphoto` x8, `.ai` x7, `.dll` x6, `.psd` x5, `.md` x4, `.defines` x4


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.visualscripting; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.visualscripting@1; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)