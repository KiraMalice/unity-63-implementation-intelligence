# com.unity.dt.app-ui 2.2.4 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): Docs=178; Documentation~=134; Editor=104; PackageResources=3839; Plugins~=22; Runtime=870; Samples~=231; Tests=380
- C# source files in distribution: 627.
- Managed assemblies in this package: 4 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| EnumToLowerCase | 1.0.0.0 | Runtime/SourceGenerators/netstandard2.0/EnumToLowerCase.dll | 15 | 2 | 42 | REC-7664c41c5f5710fd |
| MVVMSourceGenerators | 1.0.0.0 | Runtime/MVVM/SourceGenerators/netstandard2.0/MVVMSourceGenerators.dll | 22 | 4 | 72 | REC-734fbfb2093b46ec |
| Markdig | 0.37.0.0 | Runtime/Markdown/Plugins/Markdig.dll | 403 | 314 | 2457 | REC-dc3e4023b7b9ae6f |
| UxmlCloneTreeGenerator | 1.0.0.0 | Runtime/SourceGenerators/netstandard2.0/UxmlCloneTreeGenerator.dll | 11 | 1 | 30 | REC-4d69d97ef4ce4771 |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/AppUISetup.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/PackageManager/AIAgentExtension.cs |
| initialization | RuntimeInitializeOnLoadMethod | 4 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/Core/AppUI.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/Core/AppUIManagerBehaviour.cs |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 6 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/Redux/PartitionedState.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/UI/Components/BaseGridView.cs |
| serialization | SerializeReference | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/Navigation/NavDestination.cs |
| serialization | Serializable | 50 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/PackageManager/AIAgentExtensionUI.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/Core/AssetReference.cs |
| architecture | ScriptableObject | 26 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/AppUISettingsProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/Core/AppUI.cs |
| architecture | Provider-typed members | 4 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/AppUISettingsProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/MVVM/DependencyInjection/ServiceProvider.cs |
| architecture | Registry-typed members | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/TextMateLib/Registry.cs |
| architecture | Factory-typed members | 117 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Plugins~/skills/app-ui-navigation/examples/navigation-setup.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/Markdown/MarkdownView.cs |
| events | UnityEvent | 0 |  |
| events | C# event | 2 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/MVVM/Input/AsyncRelayCommand.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Runtime/MVVM/Input/AsyncRelayCommand{T}.cs |
| editor | EditorWindow | 4 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/IconBrowser.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/Storybook.cs |
| editor | SettingsProvider | 8 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/AppUISettingsProvider.cs |
| editor | PropertyDrawer | 25 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/Drawers.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/Navigation/DefaultDestinationTemplateDrawer.cs |
| threading | async/await | 171 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Editor/Storybook.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.dt.app-ui-2.2.4/package/Plugins~/skills/app-ui/examples/mvvm-example.cs |
| threading | Task | 0 |  |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Restricted.
- Publication decision: metadata-and-link-only.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
