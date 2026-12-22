# Implementation Dossier — com.unity.multiplayer.center 1.0.1

- Scope: `com.unity.multiplayer.center@1.0.1#cache` (PackageCache/builtin)
- Evidence tier: **TIER_C** · Provenance: `EDITOR_DISTRIBUTED_SOURCE_VERIFIED`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 21 (computed_estimate, score 0.3020) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.multiplayer.center` version `1.0.1`
- Display name: Multiplayer Center
- Description: The multiplayer center provides a starting point to create multiplayer games. It will recommend specific packages and enable you to easily access integrations, samples and documentation.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.modules.uielements` 1.0.0
- Source availability: 63 files · Samples: 2 in-scope files · Tests: 0 in-scope files · Docs: 8 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 62 · Types detected: 121 · Namespaces: 11

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.Multiplayer.Center.Common | - | all / - | - |
| Unity.Multiplayer.Center.Editor | Unity.Multiplayer.Center.Common | Editor / - | - |
| Unity.Multiplayer.Center.Editor.Tests | UnityEngine.TestRunner, UnityEditor.TestRunner, Unity.Multiplayer.Center.Editor, Unity.Multiplayer.Center.Common, Unity.Multiplayer.Center.Integrations | Editor / - | UNITY_INCLUDE_TESTS |
| Unity.Multiplayer.Center.Tests | UnityEngine.TestRunner, UnityEditor.TestRunner, Unity.InputSystem | all / - | UNITY_INCLUDE_TESTS |

Unity base-class usage (source-derived): `EditorWindow` x2, `Editor` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 6:

| Attribute | File | Line |
|---|---|---|
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.multiplayer.center@f01f4ba8d00a\Editor\MultiplayerCenterWindow\MultiplayerCenterWindow.cs | 47 |
| SerializeReference | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.multiplayer.center@f01f4ba8d00a\Editor\MultiplayerCenterWindow\TabGroup.cs | 77 |
| SerializeReference | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.multiplayer.center@f01f4ba8d00a\Editor\OnBoarding\GettingStartedTabView.cs | 21 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.multiplayer.center@f01f4ba8d00a\Editor\Questionnaire\QuestionnaireEditor.cs | 14 |
| SerializeReference | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.multiplayer.center@f01f4ba8d00a\Editor\Recommendations\PreReleaseHandling.cs | 11 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.multiplayer.center@f01f4ba8d00a\Editor\Recommendations\RecommenderSystemDataObject.cs | 14 |

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.multiplayer.center@f01f4ba8d00a\Editor\MultiplayerCenterWindow\MultiplayerCenterWindow.cs)

```csharp
[MenuItem("Window/Multiplayer/Multiplayer Center")]
        public static void OpenWindow()
        {
            var showUtility = false; // TODO: figure out if it would be a good idea to have a utility window (always on top, cannot be tabbed)
            GetWindow<MultiplayerCenterWindow>(showUtility, "Multiplayer Center", true);
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.multiplayer.center@f01f4ba8d00a\Editor\Recommendations\RecommenderSystemDataObject.cs)

```csharp
[MenuItem("Multiplayer/Recommendations/Populate Default Recommendation Data")]
        public static void CreateDefaultInstance()
        {
            instance.RecommenderSystemData = RecommendationAssetUtils.PopulateDefaultRecommendationData();
            instance.ForceSave();
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 0 files
- IDisposable implementations in 0 files
- Event declarations: 12
- Registration/dispatch call sites: 9
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 5
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 5
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 3
- File types in scope: `.meta` x124, `.cs` x62, `.png` x34, `.md` x4, `.asmdef` x4, `.uss` x3, `.json` x2, `.questionnaire` x1, `.recommendations` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.multiplayer.center; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.multiplayer.center@f01f4ba8d00a
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)