# Implementation Dossier — com.unity.inputsystem 1.20.1

- Scope: `com.unity.inputsystem@1.20.1#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `PACKAGE_METADATA_REVISION_DECLARED_ONLY`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 31 (computed_estimate, score 0.2720) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.inputsystem` version `1.20.1`
- Display name: Input System
- Description: A new input system which can be used as a more extensible and customizable alternative to Unity's classic input system in UnityEngine.Input.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.modules.uielements` 1.0.0
- Source availability: 488 files · Samples: 382 in-scope files · Tests: 22 in-scope files · Docs: 372 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 443 · Types detected: 998 · Namespaces: 43

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.InputSystem.DocCodeSamples | GUID:75469ad4d38634e559750d17036d5f7c | Editor / - | - |
| Unity.InputSystem | Unity.ugui | all / - | - |
| Unity.InputSystem.ForUI.Editor | Unity.InputSystem, Unity.InputSystem.ForUI | Editor / - | - |
| Unity.InputSystem.ForUI | Unity.InputSystem | all / - | - |
| Unity.InputSystem.IntegrationTests | GUID:75469ad4d38634e559750d17036d5f7c, GUID:dc04f38471c3a459fb4d31124ee9127d, GUID:27619889b8ba8c24980f49ee34dbb44a, GUID:0acc523941302664db1f4e527237feb3, GUID:d46adbc216ac24e9a86f26d7a54b2384, GUID:92e8d8d0b9a5e4f44b24c3e04451d190 | all / - | UNITY_INCLUDE_TESTS, UNITY_INCLUDE_TESTS |
| Unity.InputSystem.TestFramework | Unity.InputSystem, UnityEngine.TestRunner, UnityEditor.TestRunner | all / - | UNITY_TESTS_FRAMEWORK |

Unity base-class usage (source-derived): `MonoBehaviour` x57, `Editor` x11, `EditorWindow` x8, `ScriptableObject` x7, `PropertyDrawer` x6, `AssetPostprocessor` x3, `SettingsProvider` x2, `ScriptedImporter` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 59:

| Attribute | File | Line |
|---|---|---|
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\DownloadableSample.cs | 15 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\InputSystemEditorInitializer.cs | 17 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\InputSystemEditorInitializer.cs | 122 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\InputSystemPackageControl.cs | 17 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\InputSystemPluginControl.cs | 19 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\AssetImporter\InputActionAssetEditor.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\AssetImporter\InputActionImporter.cs | 329 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\AssetImporter\InputActionImporterEditor.cs | 16 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Debugger\InputDebuggerWindow.cs | 46 |
| DidReloadScripts | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Internal\AdvancedDropdown\AdvancedDropdownWindow.cs | 543 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\EnhancedTouch\TouchSimulationEditor.cs | 7 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\EnhancedTouch\TouchSimulationEditor.cs | 12 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\EnhancedTouch\TouchSimulationEditor.cs | 36 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\HID\HIDSupportEditorInitializer.cs | 11 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\InputForUI\InputActionAssetVerifier.cs | 9 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\OnScreen\OnScreenStickEditor.cs | 8 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\PlayerInput\PlayerInputEditor.cs | 23 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\PlayerInput\PlayerInputManagerEditor.cs | 12 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\Steam\SteamIGAConverter.cs | 85 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\Steam\SteamIGAConverter.cs | 123 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\Steam\SteamIGAConverter.cs | 687 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\Steam\SteamIGAConverter.cs | 693 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\Steam\SteamIGAConverter.cs | 718 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\Steam\SteamIGAConverter.cs | 733 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\UI\InputSystemUIInputModuleEditor.cs | 12 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\UI\InputSystemUIInputModuleEditor.cs | 13 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Plugins\UI\StandaloneInputModuleEditor.cs | 12 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Settings\InputSettingsProvider.cs | 35 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Settings\InputSettingsProvider.cs | 513 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\UITKAssetEditor\InputActionsEditorSettingsProvider.cs | 306 |
| ExecuteInEditMode | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputManager.cs | 3223 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 58 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 66 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 144 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 172 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 776 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 776 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 778 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 800 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Runtime\InputSystem.cs | 809 |

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\InputSystemPackageControl.cs)

```csharp
[InitializeOnLoadMethod]
        static void  SubscribePackageManagerEvent()
        {
            //There's a number of cases where it might not be called, for instance if the user changed the project manifest and deleted the Library folder before opening the project
            UnityEditor.PackageManager.Events.registeringPackages += CheckForInputSystemPackageRemoved;
        }
```

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\InputSystemPluginControl.cs)

```csharp
[InitializeOnLoadMethod]
        private static void CheckForExtension()
        {
            ThrowWarningOnMissingPlugin();
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\AssetImporter\InputActionImporter.cs)

```csharp
[MenuItem("Assets/Create/Input Actions")]
        public static void CreateInputAsset()
        {
            #if UNITY_6000_4_OR_NEWER
            ProjectWindowUtil.CreateAssetWithTextContent("New Actions." + InputActionAsset.Extension,
                InputActionAsset.kDefaultAssetLayoutJson, InputActionAssetIconLoader.LoadAssetIcon());
            #else
            ProjectWindowUtil.CreateAssetWithContent("New Actions." + InputActionAsset.Extension,
                InputActionAsset.kDefaultAssetLayoutJson, InputActionAssetIconLoader.LoadAssetIcon());
            #endif
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.inputsystem-1.20.1\package\InputSystem\Editor\Debugger\InputDebuggerWindow.cs)

```csharp
[MenuItem("Window/Analysis/Input Debugger", false, 2100)]
        public static void CreateOrShow()
        {
            if (s_Instance == null)
            {
                s_Instance = GetWindow<InputDebuggerWindow>();
                s_Instance.Show();
            }
            else
            {
                s_Instance.Show();
                s_Instance.Focus();
            }
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 4 files
- IDisposable implementations in 30 files
- Event declarations: 79
- Registration/dispatch call sites: 319
- Coroutine call sites: 0 · async/await sites: 3
- try/catch sites: 86
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 109
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x704, `.cs` x443, `.png` x151, `.uxml` x9, `.asmdef` x6, `.json` x4, `.uss` x4, `.md` x3, `.p7m` x1, `(none)` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.inputsystem; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.inputsystem@1; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.inputsystem-1.20.1/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)