# Implementation Dossier — com.unity.collab-proxy 2.14.0

- Scope: `com.unity.collab-proxy@2.14.0#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 2 (baseline_ranked, score 0.6797) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.collab-proxy` version `2.14.0`
- Display name: Unity Version Control
- Description: The package gives you the ability to use Unity Version Control in the Unity editor. To use Unity Version Control, a subscription is required. Learn more about how you can get started for free by visiting https://unity.com/solutions/version-control
- Unity version field: `6000.0`
- Dependencies declared: none
- Source availability: 925 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 55 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 925 · Types detected: 1317 · Namespaces: 143

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.PlasticSCM.Editor | - | Editor / - | - |
| Unity.PlasticSCM.Editor.Assistant | Unity.AI.Assistant.Runtime, Unity.PlasticSCM.Editor | Editor / - | - |
| Unity.PlasticSCM.Editor.Entities | Unity.PlasticSCM.Editor, Unity.Scenes | Editor / - | - |
| Unity.CollabProxy.Editor | Unity.PlasticSCM.Editor | Editor / - | - |

Unity base-class usage (source-derived): `EditorWindow` x12, `AssetPostprocessor` x2, `Editor` x1, `ScriptableObject` x1, `SettingsProvider` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 12:

| Attribute | File | Line |
|---|---|---|
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\PackageEntryPoint.cs | 11 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\UVCSMenuItem.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\UVCSMenuItem.cs | 13 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\UVCSMenuItem.cs | 20 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\Diff\DiffMergeColorThemeSetter.cs | 7 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\Entities\HierarchyExtensions.cs | 6 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\Inspector\Properties\PropertiesViewer.cs | 17 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\UI\Images.cs | 13 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\UnityInternals\UnityInternalsInjector.cs | 14 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\UnityInternals\UVCSToolbarBoostrap.cs | 11 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\UnityInternals\UVCSToolbarBoostrap_Legacy.cs | 10 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\_Deprecated\Settings\PlasticProjectSettingsProvider.cs | 23 |

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.collab-proxy-2.14.0\package\Editor\UVCSMenuItem.cs)

```csharp
[MenuItem(MENU_ITEM_NAME, false, 0)]
#else
        // Display the menu item in alphabetical order,
        // after Window/Search and before Window/Asset Store
        [MenuItem(MENU_ITEM_NAME, false, 1301)]
#endif
        static void ShowUVCSWindow()
        {
            SwitchUVCSPlugin.OnIfNeeded(UVCSPlugin.Instance);
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 6 files
- IDisposable implementations in 9 files
- Event declarations: 69
- Registration/dispatch call sites: 150
- Coroutine call sites: 0 · async/await sites: 266
- try/catch sites: 157
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 23
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x1571, `.cs` x925, `.png` x317, `.txt` x93, `.md` x26, `.dll` x12, `.uss` x11, `.uxml` x9, `.asmdef` x4, `.dylib` x3


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.collab-proxy; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.collab-proxy@2; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)