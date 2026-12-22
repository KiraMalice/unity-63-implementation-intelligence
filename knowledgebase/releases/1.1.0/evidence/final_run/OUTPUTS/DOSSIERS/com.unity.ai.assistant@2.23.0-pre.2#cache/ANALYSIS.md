# Implementation Dossier — com.unity.ai.assistant 2.23.0-pre.2

- Scope: `com.unity.ai.assistant@2.23.0-pre.2#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 1 (baseline_ranked, score 0.8227) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.ai.assistant` version `2.23.0-pre.2`
- Display name: Assistant
- Description: Assistant is a generative AI tool integrated into the Unity Editor to explore ideas, answer questions, and perform actions directly in the project. Use natural-language prompts to interact with Assistant in a conversation-based interface. Depending on the mode you choose, Assistant can either provide guidance or take action in your scene and assets.

Ask
Focuses on explanation and guidance. Assistant answers questions, suggests workflows, and inspects your project using read-only tools without modifying your content.

Agent
Focuses on action. Assistant can create, modify, or remove objects and
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.nuget.newtonsoft-json` 3.2.1, `com.unity.modules.unitywebrequest` 1.0.0, `com.unity.modules.uielements` 1.0.0, `com.unity.2d.sprite` 1.0.0, `com.unity.mathematics` 1.3.2, `com.unity.nuget.mono-cecil` 1.11.5
- Source availability: 2057 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 199 docs; 1 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 2057 · Types detected: 3086 · Namespaces: 236

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.AI.Assistant.Editor | Unity.AI.Assistant.Bridge.Editor, Unity.AI.Assistant.Agent.Dynamic.Extension.Editor, Unity.AI.Toolkit.Accounts, Unity.AI.Toolkit.Async, Unity.AI.Toolkit.Chat, Unity.AI.Toolkit.Asset, Unity.AI.Assistant.Runtime, Unity.AI.Tracing | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.Annotations.Editor | - | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.API.Editor | Unity.AI.Assistant.Editor, Unity.AI.Assistant.UI.Editor, Unity.AI.Assistant.Bridge.Editor, Unity.AI.Assistant.Runtime | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.AssetGenerators.Editor | GUID:54873ba724a78469988c8aafb2abf4e2, GUID:aa454c0a07d2f4c6d8e03da09405270b, GUID:e3051e6249837eb4aa4eeeb16fa62de2, GUID:1395b03e142ba0a44a7e77b3d90f334b, Unity.AI.Toolkit.Async | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.Integrations.Profiler.Editor | Unity.AI.Assistant.Editor, Unity.AI.Assistant.API.Editor, Unity.AI.Assistant.Runtime, Unity.AI.Assistant.Bridge.Editor, Unity.AI.Assistant.Tools.Editor | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.Integrations.Sample.Editor | Unity.AI.Assistant.Editor, Unity.AI.Assistant.API.Editor, Unity.AI.Assistant.Bridge.Editor, Unity.AI.Assistant.Runtime | Editor / - | ASSISTANT_INTERNAL, !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.Agent.Dynamic.Extension.Editor | - | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.ControlsModuleCheck.Editor | - | Editor / - | UIELEMENTS_CONTROLS_SPLIT, !UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.Bridge.Editor | - | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.UI.Editor | Unity.AI.Assistant.Editor, Unity.AI.Assistant.Bridge.Editor, Unity.AI.Assistant.Agent.Dynamic.Extension.Editor, Unity.AI.Toolkit.Accounts, Unity.AI.Assistant.Runtime, Unity.AI.Assistant.Tools.Editor, Unity.AI.Assistant.Annotations.Editor, Unity.AI.Tracing, Unity.AI.Toolkit.Async | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Search.Editor | Unity.AI.Toolkit.Async, Unity.Mathematics, HFDownloader, Unity.AI.Assistant.Runtime, Unity.AI.Assistant.Editor, Unity.AI.Toolkit.Utility, Unity.InferenceEngine | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| HFDownloader | - | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Animate | GUID:7797e0188c0e48d680b1acd6f59a8f63, GUID:a38a99c5efe5445079abf3f3fbc951da, GUID:b134e7bb2da2842348549e2fca4773e5, GUID:f5475d913b2d4f92905afa1f35f6f9e4, GUID:014b346a84d6445cad431c8b47c25633, GUID:71ed23a05af4c0548a5a7d2fe2588745, GUID:44bd0c6211084984a742675e77a87c50, GUID:1377f0e8e7a89684e8178ed49f898449, GUID:6992518de2b392c4bbeada3ba0bc0db1, GUID:d8b63aba1907145bea998dd612889d6b, GUID:a67048a276c1b495097ecef74afc68d2, GUID:869cb80e36ef2c24ea3b6347dabee597, GUID:f1fa13fbbfc54ae6a2b3347716b2928e, GUID:6faae282c16541e783ea8766fb588077, GUID:5a241fc381813534d9cc6d07eb989239, GUID:14a6491feb19afe40819e117acbaedfd, GUID:54873ba724a78469988c8aafb2abf4e2 | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Animate.Motion.Runtime | - | all / - | UNITY_EDITOR, !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Assistant.Tools.Editor | Unity.AI.Assistant.Editor, Unity.AI.Assistant.Runtime, Unity.AI.Assistant.Agent.Dynamic.Extension.Editor, Unity.AI.Toolkit.Compliance, Unity.AI.Search.Editor, Unity.AI.Assistant.Bridge.Editor | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.Asset | GUID:b134e7bb2da2842348549e2fca4773e5, GUID:a38a99c5efe5445079abf3f3fbc951da, GUID:5547c4aa907443f5a88155906c8d4cdd, GUID:6faae282c16541e783ea8766fb588077, GUID:5a241fc381813534d9cc6d07eb989239 | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.Contexts | - | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.IO | GUID:6faae282c16541e783ea8766fb588077, GUID:014b346a84d6445cad431c8b47c25633, GUID:5a241fc381813534d9cc6d07eb989239, GUID:d8b63aba1907145bea998dd612889d6b, GUID:06b9bbe578b940df8cc31a3f75249fdf | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.IO.Srp | GUID:457756d89b35d2941b3e7b37b4ece6f1 | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.Redux | GUID:b134e7bb2da2842348549e2fca4773e5, GUID:5a241fc381813534d9cc6d07eb989239, GUID:14a6491feb19afe40819e117acbaedfd | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.Sdk | GUID:6faae282c16541e783ea8766fb588077, GUID:5a241fc381813534d9cc6d07eb989239, GUID:a67048a276c1b495097ecef74afc68d2, GUID:1377f0e8e7a89684e8178ed49f898449 | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.Tools | GUID:6faae282c16541e783ea8766fb588077, GUID:014b346a84d6445cad431c8b47c25633, GUID:a38a99c5efe5445079abf3f3fbc951da, GUID:b134e7bb2da2842348549e2fca4773e5, GUID:7ff3712c342c8c2449b71ffa53e54e35, GUID:d65283a8512443a8b3317cfbaf7c6bcf, GUID:05990677ab48a45a584e7c14678e9d75, GUID:5de4c7f0df175fe4fa90c354e685b7e4, GUID:d89d85eb4e42c47f38e1493aab2b1ad7, GUID:44bd0c6211084984a742675e77a87c50, GUID:6992518de2b392c4bbeada3ba0bc0db1, GUID:14a6491feb19afe40819e117acbaedfd, GUID:1377f0e8e7a89684e8178ed49f898449 | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.UI | GUID:6faae282c16541e783ea8766fb588077, GUID:014b346a84d6445cad431c8b47c25633, GUID:a67048a276c1b495097ecef74afc68d2, GUID:a38a99c5efe5445079abf3f3fbc951da, GUID:5a241fc381813534d9cc6d07eb989239, GUID:b134e7bb2da2842348549e2fca4773e5, GUID:14a6491feb19afe40819e117acbaedfd, GUID:1377f0e8e7a89684e8178ed49f898449, GUID:2c573e6b271651846a79655161004c5b, GUID:5547c4aa907443f5a88155906c8d4cdd | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Generators.UI.AIDropdownIntegrations | GUID:014b346a84d6445cad431c8b47c25633, GUID:a67048a276c1b495097ecef74afc68d2, GUID:14a6491feb19afe40819e117acbaedfd | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |
| Unity.AI.Image | GUID:a38a99c5efe5445079abf3f3fbc951da, GUID:b134e7bb2da2842348549e2fca4773e5, GUID:f5475d913b2d4f92905afa1f35f6f9e4, GUID:014b346a84d6445cad431c8b47c25633, GUID:71ed23a05af4c0548a5a7d2fe2588745, GUID:44bd0c6211084984a742675e77a87c50, GUID:1377f0e8e7a89684e8178ed49f898449, GUID:6992518de2b392c4bbeada3ba0bc0db1, GUID:a67048a276c1b495097ecef74afc68d2, GUID:869cb80e36ef2c24ea3b6347dabee597, GUID:5547c4aa907443f5a88155906c8d4cdd, GUID:f1fa13fbbfc54ae6a2b3347716b2928e, GUID:6faae282c16541e783ea8766fb588077, GUID:5a241fc381813534d9cc6d07eb989239, GUID:14a6491feb19afe40819e117acbaedfd, GUID:2c573e6b271651846a79655161004c5b, GUID:54873ba724a78469988c8aafb2abf4e2 | Editor / - | !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT |

Unity base-class usage (source-derived): `EditorWindow` x27, `AssetPostprocessor` x13, `ScriptableObject` x8, `SettingsProvider` x2, `MonoBehaviour` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 188:

| Attribute | File | Line |
|---|---|---|
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\AssistantProtocolInitializer.cs | 15 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Analytics\AIAssistantAnalytics.cs | 17 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\AssetGenerators\AssetGenerationCostCalculator.cs | 14 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\AssetGenerators\Tools\GenerateAssetTool.cs | 866 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Checkpoint\AssistantCheckpoints.cs | 17 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Context\ImageReferenceImporter.cs | 100 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Diagnostics\AssistantPerfMenu.cs | 8 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Diagnostics\AssistantPerfMenu.cs | 19 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Diagnostics\AssistantPerfMenu.cs | 26 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Diagnostics\AssistantPerfMenu.cs | 33 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Diagnostics\AssistantPerfMenu.cs | 42 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\FunctionCalling\ToolValidator.cs | 58 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\FunctionCalling\Permissions\ListRegisteredTools.cs | 12 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\FunctionCalling\Permissions\ToolPermissionValidator.cs | 19 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\FunctionCalling\Permissions\ToolPermissionValidator.cs | 41 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Integrations\Profiler\ProfilerAssistant.cs | 19 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Integrations\Profiler\ProfilingSummaryTools.cs | 12 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Integrations\Profiler\ProjectAuditorAssistant.cs | 19 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Integrations\Sample\ApiExample.cs | 19 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\MCP\McpInitializer.cs | 18 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Relay\McpSessionBuffer.cs | 20 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Relay\McpSessionBuffer.cs | 28 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Relay\RelayPersistenceService.cs | 21 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Relay\RelayService.cs | 120 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Relay\RelayService.cs | 123 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Relay\RelayService.cs | 144 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Relay\RelayService.cs | 239 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\SessionBanner\AssistantPackageAutoUpdater.cs | 10 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Settings\AssistantEditorPreferences.Permissions.cs | 185 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Settings\AssistantEditorPreferences.Skills.cs | 52 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Skills\SkillsRegistryInitializer.cs | 17 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Utils\AccessTokenRefreshUtility.cs | 8 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\ControlsModuleCheck\ControlsModuleCheck.cs | 10 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\InternalBridge\ConsoleUtils.cs | 360 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\UI\AssistantUISettingsProvider.cs | 9 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\UI\Scripts\AssistantProjectSettingsProvider.cs | 9 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\UI\Scripts\AssistantSettingsProvider.cs | 9 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\UI\Scripts\AssistantWindow.cs | 60 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\UI\Scripts\ConsoleUI.cs | 28 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\UI\Scripts\GatewayPreferencesProvider.cs | 10 |

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Analytics\AIAssistantAnalytics.cs)

```csharp
[InitializeOnLoadMethod]
        static void RegisterDropdownAnalytics()
        {
#if UNITY_6000_3_OR_NEWER
            AIDropdownController.OnDropdownOpened += ReportUITriggerLocalAIDropdownOpenedEvent;
#else
            AIToolbarButtonLegacy.OnDropdownOpened += ReportUITriggerLocalAIDropdownOpenedEvent;
#endif
        }
```

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Context\ImageReferenceImporter.cs)

```csharp
[InitializeOnLoadMethod]
        static void SweepStaleEntries()
        {
            try
            {
                if (!Directory.Exists(k_Folder))
                    return;

                var cutoff = DateTime.UtcNow - k_Ttl;
                foreach (var path in Directory.EnumerateFiles(k_Folder))
                {
                    if (path.EndsWith(".meta", StringComparison.OrdinalIgnoreCase))
                        continue;
                    try
                    {
                        if (File.GetLastWriteTimeUtc(path) >= cutoff)
                            continue;
                        AssetDatabase.DeleteAsset(path.Replace('\\', '/'));
                    }
                    catch { /* Per-file failures are not fatal */ }
                }
            }
            catch { /* Best-effort cleanup; never block editor startup. */ }
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\Diagnostics\AssistantPerfMenu.cs)

```csharp
[MenuItem(k_TogglePath, false, 2000)]
        static void Toggle()
        {
            AssistantPerf.SetEnabled(!AssistantPerf.Enabled);
            Menu.SetChecked(k_TogglePath, AssistantPerf.Enabled);
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ai.assistant-2.23.0-pre.2\package\Editor\Assistant\FunctionCalling\ToolValidator.cs)

```csharp
[MenuItem("AI Assistant/Internals/Tools/Check Definitions")]
        public static void ValidateAllTools()
        {
            ValidateAllAgentToolsAsync();
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 12 files
- IDisposable implementations in 50 files
- Event declarations: 312
- Registration/dispatch call sites: 615
- Coroutine call sites: 0 · async/await sites: 2846
- try/catch sites: 1392
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 1086
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 24
- File types in scope: `.meta` x3411, `.cs` x2057, `.uxml` x290, `.uss` x217, `.png` x197, `.api` x42, `.asmdef` x41, `.wav` x22, `.dll` x17, `.md` x16


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.ai.assistant; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.ai.assistant@2; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)