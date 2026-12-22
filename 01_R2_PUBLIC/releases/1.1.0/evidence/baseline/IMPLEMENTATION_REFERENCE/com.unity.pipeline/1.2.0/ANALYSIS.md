# com.unity.pipeline 1.2.0 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): .claude=3; CodeGen=4; Documentation~=61; Editor=388; Runtime=392
- C# source files in distribution: 347.
- Managed assemblies in this package: 6 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| IlInterpreterAnalyzer | 1.0.0.0 | Runtime/Analyzers/IlInterpreterAnalyzer.dll | 9 | 1 | 21 | REC-e65860165aa99d6b |
| UnityPipeline.Microsoft.CodeAnalysis | 3.11.0.0 | Runtime/Plugins/CodeAnalysis/UnityPipeline.Microsoft.CodeAnalysis.dll | 2050 | 446 | 17234 | REC-6acd32f809023e00 |
| UnityPipeline.Microsoft.CodeAnalysis.CSharp | 3.11.0.0 | Runtime/Plugins/CodeAnalysis/UnityPipeline.Microsoft.CodeAnalysis.CSharp.dll | 2582 | 312 | 30876 | REC-274a8d00aca39bdf |
| UnityPipeline.System.Collections.Immutable | 10.0.0.1 | Runtime/Plugins/CodeAnalysis/UnityPipeline.System.Collections.Immutable.dll | 228 | 49 | 1596 | REC-27e74e6a9c971c4e |
| UnityPipeline.System.Reflection.Metadata | 10.0.0.1 | Runtime/Plugins/CodeAnalysis/UnityPipeline.System.Reflection.Metadata.dll | 554 | 272 | 3897 | REC-8e871b53f30a21bd |
| UnityPipeline.System.Runtime.CompilerServices.Unsafe | 6.0.3.0 | Runtime/Plugins/CodeAnalysis/UnityPipeline.System.Runtime.CompilerServices.Unsafe.dll | 6 | 1 | 48 | REC-cbb68a3cf9202dfc |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 34 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/EditorDialogStateMirror.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/EditorMethodReloadWatcher.cs |
| initialization | RuntimeInitializeOnLoadMethod | 4 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Runtime/Console/ConsoleLogCapture.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Runtime/PipelineService/PipelineServiceDescriptor/PipelineDescriptorPublisher.cs |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 0 |  |
| serialization | SerializeReference | 0 |  |
| serialization | Serializable | 124 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/PipelineAnalytics.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/Commands/MenuItemCommand.cs |
| architecture | ScriptableObject | 5 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/EditorPipelineConfig.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/Commands/Assets/AssetCommands.cs |
| architecture | Provider-typed members | 2 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/EditorPipelineSettingsProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/RuntimePipelineSettingsProvider.cs |
| architecture | Registry-typed members | 5 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/Commands/WaitRegistry.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Runtime/CommandExecution/CommandRegistry/CommandRegistry.cs |
| architecture | Factory-typed members | 0 |  |
| events | UnityEvent | 0 |  |
| events | C# event | 0 |  |
| editor | EditorWindow | 0 |  |
| editor | SettingsProvider | 17 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/EditorPipelineConfig.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/EditorPipelineConfigEditor.cs |
| editor | PropertyDrawer | 0 |  |
| threading | async/await | 348 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/BuildProcessors/PlayerAssemblyMetadataWalk.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/Commands/AutoTickCommand.cs |
| threading | Task | 10 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/Commands/PushReloadCommand.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.pipeline-1.2.0/package/Editor/Commands/Profiling/AnalysisSlicer.cs |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Restricted.
- Publication decision: metadata-and-link-only.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
