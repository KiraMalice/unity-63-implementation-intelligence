# com.unity.collab-proxy 2.14.0 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): AIAssistantSkills=44; Documentation~=29; Editor=2689; Lib=226
- C# source files in distribution: 925.
- Managed assemblies in this package: 7 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| Onigwrap | 1.0.10.0 | Lib/Editor/TextMateSharp/Onigwrap/OnigwrapPlastic.dll | 16 | 9 | 68 | REC-0e730b3550d337e6 |
| TextMateSharp | 2.0.3.0 | Lib/Editor/TextMateSharp/TextMateSharpPlastic.dll | 144 | 99 | 1046 | REC-ed39bbec0be0f4ba |
| TextMateSharp.Grammars | 2.0.3.0 | Lib/Editor/TextMateSharp/TextMateSharpPlastic.Grammars.dll | 27 | 22 | 263 | REC-9cd7e32545757162 |
| Unity.Plastic.Antlr3.Runtime | 3.5.0.2 | Lib/Editor/Unity.Plastic.Antlr3.Runtime.dll | 108 | 95 | 1446 | REC-4770080d7d4df09e |
| Unity.Plastic.Newtonsoft.Json | 13.0.0.0 | Lib/Editor/Unity.Plastic.Newtonsoft.Json.dll | 507 | 143 | 4376 | REC-f4af92b039bc98c5 |
| log4net | 3.3.1.0 | Lib/Editor/log4netPlastic.dll | 330 | 215 | 2652 | REC-9d627f703b16c263 |
| unityplastic | 11.0.16.10484 | Lib/Editor/unityplastic.dll | 5403 | 3769 | 33283 | REC-7e94a2eb5532c102 |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 7 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/PackageEntryPoint.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/Diff/DiffMergeColorThemeSetter.cs |
| initialization | RuntimeInitializeOnLoadMethod | 0 |  |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 42 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/CloudDrive/CreateWorkspace/CollaboratorsListViewHeaderState.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/Developer/UpdateReport/UpdateReportListHeaderState.cs |
| serialization | SerializeReference | 0 |  |
| serialization | Serializable | 19 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/ViewSwitcher.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/CloudDrive/CreateWorkspace/CollaboratorsListViewHeaderState.cs |
| architecture | ScriptableObject | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/Inspector/Properties/SelectedRepObjectInfoData.cs |
| architecture | Provider-typed members | 9 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/UnityAssemblyLocationProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/Assistant/Tools/UnityVersionControlApiProvider.cs |
| architecture | Registry-typed members | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/UI/ThreadWaiterRegistry.cs |
| architecture | Factory-typed members | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/XxHash128HashingAlgorithm.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/CodeEditor/Search/SearchStrategyFactory.cs |
| events | UnityEvent | 0 |  |
| events | C# event | 7 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/CodeEditor/TextEditor.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/CodeEditor/TextEditorComponent.cs |
| editor | EditorWindow | 12 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/UVCSWindow.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/CloudDrive/CloudDriveWindow.cs |
| editor | SettingsProvider | 15 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/SwitchUVCSPlugin.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/UVCSPlugin.cs |
| editor | PropertyDrawer | 0 |  |
| threading | async/await | 268 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/Api/UnityVersionControlApi.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/AssetsUtils/RefreshAsset.cs |
| threading | Task | 55 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/UVCSPlugin.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collab-proxy-2.14.0/package/Editor/UVCSWindow.cs |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Restricted.
- Publication decision: metadata-and-link-only.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
