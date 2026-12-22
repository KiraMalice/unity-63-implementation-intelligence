# com.unity.ai.inference 2.6.1 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): Documentation~=60; Editor=295; Runtime=1105; Samples~=113; ThirdParty=1052
- C# source files in distribution: 1033.
- Managed assemblies in this package: 2 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| Google.Protobuf_Packed | 3.21.12.0 | Editor/ONNX/Google.Protobuf_Packed.dll | 428 | 155 | 4590 | REC-1a5e2ce86da4cfed |
| SourceGenerators | 1.0.0.0 | Runtime/Core/SourceGenerator/SourceGenerators.dll | 19 | 10 | 87 | REC-c2a49ef0d7e78531 |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Analytics/AnalyticsDefineManager.cs |
| initialization | RuntimeInitializeOnLoadMethod | 7 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Runtime/Core/Random.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Runtime/Core/Backends/CPU/BurstCPU.Backend.cs |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/ONNX/Metadata/IONNXMetadataImportCallbackReceiver.cs |
| serialization | SerializeReference | 0 |  |
| serialization | Serializable | 54 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/ModelConverterBase.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Analytics/ModelImportAnalytics.cs |
| architecture | ScriptableObject | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Runtime/Core/Internals/ModelAsset.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Runtime/Core/Internals/ModelAssetData.cs |
| architecture | Provider-typed members | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Visualizer/Editor/ModelVisualizerSettingsProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Runtime/Tokenization/Padding/BatchLongestSizeProvider.cs |
| architecture | Registry-typed members | 0 |  |
| architecture | Factory-typed members | 4 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Visualizer/Views/Inspectors/InspectorFactory.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Runtime/Core/PluginInterfaces.cs |
| events | UnityEvent | 0 |  |
| events | C# event | 0 |  |
| editor | EditorWindow | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Visualizer/Editor/ModelVisualizerWindow.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Samples~/Encrypt a model/Editor/EncryptAndSaveModel.cs |
| editor | SettingsProvider | 7 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Visualizer/Editor/ModelVisualizerSettingsProvider.cs |
| editor | PropertyDrawer | 0 |  |
| threading | async/await | 44 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Visualizer/StateManagement/GraphAsyncThunks.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Visualizer/Views/NodeView.cs |
| threading | Task | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/Editor/Visualizer/StateManagement/GraphAsyncThunks.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.inference-2.6.1/package/ThirdParty/Microsoft.Msagl/Layout/Layered/Ordering/Ordering.cs |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Restricted.
- Publication decision: metadata-and-link-only.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
