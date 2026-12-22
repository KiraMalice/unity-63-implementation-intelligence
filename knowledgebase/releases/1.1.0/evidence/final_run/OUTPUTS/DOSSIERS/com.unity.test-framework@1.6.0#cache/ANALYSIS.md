# Implementation Dossier — com.unity.test-framework 1.6.0

- Scope: `com.unity.test-framework@1.6.0#cache` (PackageCache/builtin)
- Evidence tier: **TIER_C** · Provenance: `EDITOR_DISTRIBUTED_SOURCE_VERIFIED`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 16 (computed_estimate, score 0.4000) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.test-framework` version `1.6.0`
- Display name: Test Framework
- Description: Test framework for running Edit mode and Play mode tests in Unity.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.ext.nunit` 2.0.3, `com.unity.modules.imgui` 1.0.0, `com.unity.modules.jsonserialize` 1.0.0
- Source availability: 439 files · Samples: 331 in-scope files · Tests: 0 in-scope files · Docs: 4 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 387 · Types detected: 441 · Namespaces: 36

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| TestNewCustomAssembly | - | all / - | - |
| UnityEditor.TestRunner | UnityEngine.TestRunner | Editor / - | UNITY_TESTS_FRAMEWORK |
| UnityEngine.TestRunner | - | all / - | UNITY_TESTS_FRAMEWORK |

Unity base-class usage (source-derived): `MonoBehaviour` x6, `ScriptableObject` x5, `EditorWindow` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 12:

| Attribute | File | Line |
|---|---|---|
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\TestRunnerWindow.cs | 75 |
| DidReloadScripts | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\TestRunnerWindow.cs | 93 |
| InitializeOnLoadMethod | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\Api\Analytics\AnalyticsReporter.cs | 35 |
| InitializeOnLoadMethod | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\CommandLineTest\TestStarter.cs | 10 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\GUI\TestAssets\TestScriptAssetMenuItems.cs | 16 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\GUI\TestAssets\TestScriptAssetMenuItems.cs | 26 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\GUI\TestAssets\TestScriptAssetMenuItems.cs | 36 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\GUI\TestAssets\TestScriptAssetMenuItems.cs | 46 |
| InitializeOnLoadMethod | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\TestRun\TestJobDataHolder.cs | 38 |
| DidReloadScripts | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\TestRunner\Utils\TestListCache.cs | 51 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\UnityTestProtocol\UnityTestProtocolStarter.cs | 9 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEngine.TestRunner\NUnitExtensions\Attributes\ConditionalIgnoreAttribute.cs | 57 |

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\TestRunnerWindow.cs)

```csharp
[MenuItem("Window/General/Test Runner", false, 201, false)]
        public static void ShowWindow()
        {
            s_Instance = GetWindow<TestRunnerWindow>(WindowTitle);
            s_Instance.Show();
        }
```

### Excerpt — InitializeOnLoadMethod (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\Api\Analytics\AnalyticsReporter.cs)

```csharp
[InitializeOnLoadMethod]
        private static void RegisterCallbacks()
        {
            ScriptableObject.CreateInstance<TestRunnerApi>().RegisterCallbacks(new AnalyticsTestCallback(ReportRunFinished));
        }
```

### Excerpt — InitializeOnLoadMethod (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\CommandLineTest\TestStarter.cs)

```csharp
[InitializeOnLoadMethod]
        internal static void Initialize()
        {
            new TestStarter().Init();
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.test-framework@bd7f943e9647\UnityEditor.TestRunner\GUI\TestAssets\TestScriptAssetMenuItems.cs)

```csharp
[MenuItem(addNewFolderWithTestAssemblyDefinitionMenuItem, false, 83)]
        public static void AddNewFolderWithTestAssemblyDefinition()
        {
            TestScriptAssetsCreator.Instance.AddNewFolderWithTestAssemblyDefinition();
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 11 files
- IDisposable implementations in 9 files
- Event declarations: 2
- Registration/dispatch call sites: 52
- Coroutine call sites: 4 · async/await sites: 0
- try/catch sites: 45
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 13
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x442, `.cs` x387, `.asmdef` x3, `.md` x2, `.json` x2, `(none)` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.test-framework; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.test-framework@bd7f943e9647
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)