# Implementation Dossier — com.unity.dt.app-ui 2.2.4

- Scope: `com.unity.dt.app-ui@2.2.4#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `PACKAGE_METADATA_REVISION_DECLARED_ONLY`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 6 (baseline_ranked, score 0.3519) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.dt.app-ui` version `2.2.4`
- Display name: App UI
- Description: App UI is a versatile and customizable UI library for Unity that provides essential building blocks for creating beautiful and responsive user interfaces. With support for MVVM architecture, state management, and localization, App UI simplifies app development while maintaining flexibility and extensibility. The library includes a wide range of UI components, design tokens, and symbols, all of which can be easily customized to fit your app's unique style and branding.
- Unity version field: `2021.3`
- Dependencies declared: `com.unity.modules.androidjni` 1.0.0, `com.unity.modules.uielements` 1.0.0, `com.unity.modules.physics` 1.0.0, `com.unity.modules.screencapture` 1.0.0
- Source availability: 627 files · Samples: 231 in-scope files · Tests: 380 in-scope files · Docs: 148 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 575 · Types detected: 971 · Namespaces: 26

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.AppUI.Editor | GUID:343deaaf83e0cee4ca978e7df0b80d21, GUID:2bafac87e7f4b9b418d9448d219b01ab, GUID:2f101f87087d58f4ba92ca00188e763d, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9, GUID:eec0964c48f6f4e40bc3ec2257ccf8c5, GUID:84651a3751eca9349aac36a66bba901b | Editor / - | - |
| Unity.AppUI.Navigation.Editor | GUID:2f101f87087d58f4ba92ca00188e763d, GUID:30599ed272688438b8375570b417ba36, GUID:f7898ee836234b98a20cbddc2a6e0b08, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9 | Editor / - | - |
| Unity.AppUI.Redux.Editor | GUID:2f101f87087d58f4ba92ca00188e763d, GUID:30599ed272688438b8375570b417ba36, GUID:710bb277e6ff49ed91ba164465e106ef, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9 | Editor / - | - |
| Unity.AppUI | GUID:343deaaf83e0cee4ca978e7df0b80d21, GUID:2bafac87e7f4b9b418d9448d219b01ab, GUID:eec0964c48f6f4e40bc3ec2257ccf8c5, GUID:2e77701fe0ceda44fb763f03ee704c37, GUID:84651a3751eca9349aac36a66bba901b, GUID:75469ad4d38634e559750d17036d5f7c, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9, GUID:28b0f5aedab614a1805e0c9db8369c81 | all / - | UNITY_EDITOR || !APP_UI_EDITOR_ONLY |
| Unity.AppUI.InternalAPIBridge | - | all / - | UNITY_EDITOR || !APP_UI_EDITOR_ONLY |
| Unity.AppUI.Markdown | GUID:2f101f87087d58f4ba92ca00188e763d | all / - | APPUI_ENABLE_MARKDOWN |
| Unity.AppUI.MVVM | GUID:2f101f87087d58f4ba92ca00188e763d, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9 | all / - | UNITY_EDITOR || !APP_UI_EDITOR_ONLY |
| Unity.AppUI.Navigation | GUID:2f101f87087d58f4ba92ca00188e763d, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9 | all / - | UNITY_EDITOR || !APP_UI_EDITOR_ONLY |
| Unity.AppUI.Redux | GUID:2f101f87087d58f4ba92ca00188e763d, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9 | all / - | UNITY_EDITOR || !APP_UI_EDITOR_ONLY |
| Unity.AppUI.TextMateLib | - | all / - | APPUI_ENABLE_SYNTAX_HIGHLIGHTING |
| Unity.AppUI.Undo | - | all / - | UNITY_EDITOR || !APP_UI_EDITOR_ONLY |
| Unity.AppUI.Editor.Tests | GUID:27619889b8ba8c24980f49ee34dbb44a, GUID:0acc523941302664db1f4e527237feb3, GUID:2f101f87087d58f4ba92ca00188e763d, GUID:30599ed272688438b8375570b417ba36, GUID:f7898ee836234b98a20cbddc2a6e0b08, GUID:9c739b017e1d4fdabf06fa2d84a463c3, GUID:710bb277e6ff49ed91ba164465e106ef, GUID:da2b8d7ad5bc41c99b64ba50c2e1fb8b, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9 | Editor / - | UNITY_INCLUDE_TESTS |
| Unity.AppUI.Tests | GUID:27619889b8ba8c24980f49ee34dbb44a, GUID:0acc523941302664db1f4e527237feb3, GUID:2f101f87087d58f4ba92ca00188e763d, GUID:f7898ee836234b98a20cbddc2a6e0b08, GUID:9c739b017e1d4fdabf06fa2d84a463c3, GUID:710bb277e6ff49ed91ba164465e106ef, GUID:da2b8d7ad5bc41c99b64ba50c2e1fb8b, GUID:1d0cfa0a4b984e0eb4f9a1d48aea0ce9, GUID:eec0964c48f6f4e40bc3ec2257ccf8c5, GUID:84651a3751eca9349aac36a66bba901b, GUID:28b0f5aedab614a1805e0c9db8369c81, GUID:a5a86f181c5e41f49b43345f8b0cfaf5 | all / - | UNITY_INCLUDE_TESTS |

Unity base-class usage (source-derived): `ScriptableObject` x25, `PropertyDrawer` x5, `EditorWindow` x4, `ScriptedImporter` x2, `MonoBehaviour` x2, `SettingsProvider` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 13:

| Attribute | File | Line |
|---|---|---|
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Editor\AppUISettingsProvider.cs | 39 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Editor\AppUISetup.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Editor\Navigation\NavigationGraphWindow.cs | 26 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Editor\PackageManager\AIAgentExtension.cs | 11 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Editor\Redux\DevToolsWindow.cs | 15 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Runtime\Core\AppUI.cs | 24 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Runtime\Core\AppUI.cs | 302 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Runtime\Core\AppUIManagerBehaviour.cs | 22 |
| CreateAssetMenu | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Runtime\Core\AppUISettings.cs | 10 |
| CreateAssetMenu | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Runtime\Core\EmojiDatabase.cs | 15 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Runtime\Core\Platform\Platform.cs | 24 |
| SerializeReference | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Runtime\Navigation\NavDestination.cs | 22 |
| CreateAssetMenu | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Runtime\Navigation\NavGraphViewAsset.cs | 16 |

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Editor\Navigation\NavigationGraphWindow.cs)

```csharp
[MenuItem("Window/App UI/Navigation Graph", priority = 2150)]
        static void Init()
        {
            if (s_Instance == null)
            {
                s_Instance = GetWindow<NavigationGraphWindow>();
                s_Instance.minSize = new Vector2(480, 340);
                s_Instance.titleContent = new GUIContent("Navigation Graph");
            }
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.dt.app-ui-2.2.4\package\Editor\Redux\DevToolsWindow.cs)

```csharp
[MenuItem("Window/App UI/Redux DevTools", priority = 2161)]
        static void ShowWindow()
        {
            var window = CreateWindow<DevToolsWindow>();
            window.titleContent = new UnityEngine.GUIContent("DevTools");
            window.minSize = new Vector2(740, 320);
            window.Show();
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 2 files
- IDisposable implementations in 12 files
- Event declarations: 93
- Registration/dispatch call sites: 249
- Coroutine call sites: 2 · async/await sites: 63
- try/catch sites: 48
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 49
- CreateAssetMenu hooks: 3
- SerializeReference hooks: 1
- File types in scope: `.meta` x2743, `.png` x1776, `.cs` x575, `.uss` x115, `.uxml` x90, `.asmdef` x13, `.tss` x13, `.json` x12, `.hlsl` x9, `.shader` x8


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.dt.app-ui; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.dt.app-ui@2; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)