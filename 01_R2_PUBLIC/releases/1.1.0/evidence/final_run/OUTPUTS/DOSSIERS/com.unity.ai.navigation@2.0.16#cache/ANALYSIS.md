# Implementation Dossier — com.unity.ai.navigation 2.0.16

- Scope: `com.unity.ai.navigation@2.0.16#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 32 (computed_estimate, score 0.2500) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.ai.navigation` version `2.0.16`
- Display name: AI Navigation
- Description: The AI Navigation package contains high-level components that allow you to use navmeshes to incorporate navigation and pathfinding in your game. With this package installed you can build and use navmeshes at runtime and at edit time, create dynamic obstacles, and use links to allow specific actions (like jumping) as your characters navigate between navmeshes.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.modules.ai` 1.0.0
- Source availability: 58 files · Samples: 209 in-scope files · Tests: 0 in-scope files · Docs: 114 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 34 · Types detected: 50 · Namespaces: 4

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.AI.Navigation.Editor | GUID:8c4dd21966739024fbd72155091d199e, GUID:c57630adab7a340ec94f10e4fcac12f1 | Editor / - | - |
| Unity.AI.Navigation.Editor.ConversionSystem | - | Editor / - | - |
| Unity.AI.Navigation.Updater | GUID:8c4dd21966739024fbd72155091d199e, GUID:86c9d8e67265f41469be06142c397d17, GUID:c57630adab7a340ec94f10e4fcac12f1 | Editor / - | - |
| Unity.AI.Navigation | - | all / - | - |

Unity base-class usage (source-derived): `Editor` x4, `MonoBehaviour` x4, `EditorWindow` x2, `SettingsProvider` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 20:

| Attribute | File | Line |
|---|---|---|
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavigationPreferences.cs | 74 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavigationWindow.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavigationWindow.cs | 63 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshLinkEditor.cs | 8 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshLinkEditor.cs | 391 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshModifierEditor.cs | 7 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshModifierVolumeEditor.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshModifierVolumeEditor.cs | 121 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshSurfaceEditor.cs | 14 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshSurfaceEditor.cs | 379 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshSurfaceSelectionTracker.cs | 8 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\Updater\NavigationUpdaterEditor.cs | 9 |
| ExecuteAlways | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Runtime\NavMeshLink.cs | 14 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Runtime\NavMeshLink.cs | 264 |
| ExecuteAlways | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Runtime\NavMeshModifier.cs | 12 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Runtime\NavMeshModifier.cs | 95 |
| ExecuteAlways | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Runtime\NavMeshModifierVolume.cs | 8 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Runtime\NavMeshModifierVolume.cs | 56 |
| ExecuteAlways | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Runtime\NavMeshSurface.cs | 36 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Runtime\NavMeshSurface.cs | 189 |

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavigationWindow.cs)

```csharp
[MenuItem("Window/AI/Navigation", false, 1)]
        public static void SetupWindow()
        {
            var window = GetWindow<NavigationWindow>();
            window.minSize = new Vector2(300, 360);
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshLinkEditor.cs)

```csharp
[MenuItem("GameObject/AI/NavMesh Link", false, 2002)]
        public static void CreateNavMeshLink(MenuCommand menuCommand)
        {
            var parent = menuCommand.context as GameObject;
            NavMeshComponentsGUIUtility.CreateAndSelectGameObject("NavMesh Link", parent, typeof(NavMeshLink));
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshModifierVolumeEditor.cs)

```csharp
[MenuItem("GameObject/AI/NavMesh Modifier Volume", false, 2001)]
        public static void CreateNavMeshModifierVolume(MenuCommand menuCommand)
        {
            var parent = menuCommand.context as GameObject;
            NavMeshComponentsGUIUtility.CreateAndSelectGameObject("NavMesh Modifier Volume", parent,
                typeof(NavMeshModifierVolume));
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.navigation-2.0.16\package\Editor\NavMeshSurfaceEditor.cs)

```csharp
[MenuItem("GameObject/AI/NavMesh Surface", false, 2000)]
        public static void CreateNavMeshSurface(MenuCommand menuCommand)
        {
            var parent = menuCommand.context as GameObject;
            NavMeshComponentsGUIUtility.CreateAndSelectGameObject("NavMesh Surface", parent, typeof(NavMeshSurface));
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 0 files
- IDisposable implementations in 1 files
- Event declarations: 0
- Registration/dispatch call sites: 11
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 0
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 36
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x91, `.cs` x34, `.png` x34, `.asmdef` x4, `.md` x3, `.uxml` x3, `.json` x2, `.uss` x2, `.asset` x2, `.p7m` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.ai.navigation; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.ai.navigation@2; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.navigation-2.0.16/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)