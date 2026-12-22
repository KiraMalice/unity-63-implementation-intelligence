# com.unity.visualscripting 1.9.12 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): DocCodeExamples=6; Documentation~=372; Editor=1599; Graphics=40; Runtime=1826
- C# source files in distribution: 1583.
- Managed assemblies in this package: 4 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| Unity.VisualScripting.Antlr3.Runtime | 3.1.3.22795 | Runtime/VisualScripting.Flow/Dependencies/NCalc/Unity.VisualScripting.Antlr3.Runtime.dll | 90 | 73 | 1204 | REC-9cd553f2722b6a26 |
| Unity.VisualScripting.IonicZip | 1.9.1.8 | Editor/VisualScripting.Core/Dependencies/DotNetZip/Unity.VisualScripting.IonicZip.dll | 132 | 52 | 1475 | REC-bb86abd13f079156 |
| Unity.VisualScripting.TextureAssets | 1.0.0.0 | Editor/VisualScripting.Core/EditorAssetResources/Unity.VisualScripting.TextureAssets.dll | 2 | 1 | 5 | REC-008dc0250b78f1cf |
| Unity.VisualScripting.YamlDotNet | 4.1.0.0 | Editor/VisualScripting.Core/Dependencies/YamlDotNet/Unity.VisualScripting.YamlDotNet.dll | 283 | 173 | 1499 | REC-df20d4b2e427c0c1 |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Utilities/VSUsageUtility.cs |
| initialization | RuntimeInitializeOnLoadMethod | 26 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Runtime/VisualScripting.Core/Dependencies/FullSerializer/fsAotCompilationManager.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Runtime/VisualScripting.Core/Dependencies/FullSerializer/fsConfig.cs |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 21 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Utilities/EditorSerializationUtility.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Windows/LudiqEditorWindow.cs |
| serialization | SerializeReference | 0 |  |
| serialization | Serializable | 13 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Analytics/HotkeyUsageAnalytics.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Analytics/MigrationAnalytics.cs |
| architecture | ScriptableObject | 5 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Interface/LudiqGUIUtility.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Utilities/AssetUtility.cs |
| architecture | Provider-typed members | 31 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/SettingsProvider/EditorPreferencesProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/SettingsProvider/ProjectSettingsProvider.cs |
| architecture | Registry-typed members | 0 |  |
| architecture | Factory-typed members | 0 |  |
| events | UnityEvent | 13 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/BoltGUI.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Flow/Plugin/Changelogs/Changelog_1_1_2.cs |
| events | C# event | 6 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Dependencies/ReorderableList/ReorderableListControl.cs |
| editor | EditorWindow | 8 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Dependencies/ReorderableList/ReorderableListControl.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Interface/LudiqGUIUtility.cs |
| editor | SettingsProvider | 13 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/SettingsProvider/EditorPreferencesProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/SettingsProvider/EditorPreferencesProviderView.cs |
| editor | PropertyDrawer | 19 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Inspection/InspectorProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Inspection/OptimizedPropertyDrawer.cs |
| threading | async/await | 2 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Editor/VisualScripting.Core/Variables/VariablesPanel.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.visualscripting-1.9.12/package/Runtime/VisualScripting.Flow/Framework/Time/WaitForFlow.cs |
| threading | Task | 0 |  |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Restricted.
- Publication decision: metadata-and-link-only.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
