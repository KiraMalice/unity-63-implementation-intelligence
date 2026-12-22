# com.unity.ai.assistant 2.23.0-pre.2 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): Documentation~=163; Editor=2284; Modules=3520; Plugins=42; RelayApp~=8; Runtime=496; ThirdParty~=4
- C# source files in distribution: 2057.
- Managed assemblies in this package: 17 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| AiEditorToolsSdk | 1.8.0.0 | Modules/Unity.AI.Toolkit.Sdk/Editor/AiEditorToolsSdk.dll | 301 | 79 | 2354 | REC-5516ca76792a276e |
| Google.Protobuf_AIA | 3.33.2.0 | Plugins/Shared/Google.Protobuf_AIA.dll | 380 | 184 | 4123 | REC-b55191290fb0587a |
| Markdig_AIA | 0.34.0.0 | Plugins/Markdig/Markdig_AIA.dll | 402 | 310 | 2434 | REC-1aad143d73fbe4d5 |
| Microsoft.Bcl.AsyncInterfaces_AIA | 10.0.0.1 | Plugins/Shared/Microsoft.Bcl.AsyncInterfaces_AIA.dll | 40 | 15 | 108 | REC-d124aef9860eee1e |
| Microsoft.Bcl.HashCode_AIA | 6.0.0.0 | Plugins/Shared/Microsoft.Bcl.HashCode_AIA.dll | 7 | 0 | 8 | REC-9f51b97ac98d5a70 |
| Microsoft.Bcl.Memory_AIA | 10.0.0.1 | Plugins/Shared/Microsoft.Bcl.Memory_AIA.dll | 67 | 8 | 451 | REC-6fab9e97fafd2cd2 |
| Microsoft.CodeAnalysis.CSharp_AIA | 3.11.0.0 | Plugins/CodeAnalysis/6_4/Microsoft.CodeAnalysis.CSharp_AIA.dll | 2582 | 312 | 30876 | REC-ea0afe96fa9f54dd |
| Microsoft.CodeAnalysis.CSharp_AIA | 3.11.0.0 | Plugins/CodeAnalysis/6_5/Microsoft.CodeAnalysis.CSharp_AIA.dll | 2582 | 312 | 30876 | REC-b24585188508b031 |
| Microsoft.CodeAnalysis_AIA | 3.11.0.0 | Plugins/CodeAnalysis/6_4/Microsoft.CodeAnalysis_AIA.dll | 2050 | 446 | 17234 | REC-230d8a6d07b09a29 |
| Microsoft.CodeAnalysis_AIA | 3.11.0.0 | Plugins/CodeAnalysis/6_5/Microsoft.CodeAnalysis_AIA.dll | 2050 | 446 | 17234 | REC-d99bf33be26a4e28 |
| Microsoft.ML.Tokenizers_AIA | 1.0.0.0 | Plugins/Tokenizer/Microsoft.ML.Tokenizers_AIA.dll | 133 | 34 | 1659 | REC-5e3c4088b36ecf8b |
| System.Collections.Immutable_AIA | 10.0.0.1 | Plugins/Shared/System.Collections.Immutable_AIA.dll | 228 | 49 | 1596 | REC-a7e667bc207adc0e |
| System.Reflection.Metadata_AIA | 10.0.0.1 | Plugins/Shared/System.Reflection.Metadata_AIA.dll | 554 | 272 | 3897 | REC-5c809986cf3a6736 |
| System.Runtime.CompilerServices.Unsafe_AIA | 6.0.3.0 | Plugins/Shared/System.Runtime.CompilerServices.Unsafe_AIA.dll | 6 | 1 | 48 | REC-bc620d5f769ce280 |
| System.Text.Encodings.Web_AIA | 10.0.0.1 | Plugins/Shared/System.Text.Encodings.Web_AIA.dll | 79 | 15 | 649 | REC-ce3adfaf0144c6e6 |
| System.Text.Json_AIA | 8.0.0.0 | Plugins/Shared/System.Text.Json_AIA.dll | 365 | 80 | 2943 | REC-01d7123452195db4 |
| System.Threading.Tasks.Extensions_AIA | 4.2.4.0 | Plugins/Shared/System.Threading.Tasks.Extensions_AIA.dll | 27 | 15 | 117 | REC-8ef0729c15ce2bcd |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 94 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/AssistantProtocolInitializer.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Analytics/AIAssistantAnalytics.cs |
| initialization | RuntimeInitializeOnLoadMethod | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Modules/Unity.AI.Toolkit.Accounts/Services/Core/AccountApi.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Modules/Unity.AI.Tracing/TraceSinks.cs |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 6 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Unity.AI.Search.Editor/Utilities/SerializedHashSet.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Modules/Unity.AI.Generators.UI/Utilities/AssetUndoManager.cs |
| serialization | SerializeReference | 24 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Modules/Unity.AI.Animate/Services/SessionPersistence/ObjectPersistence.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Modules/Unity.AI.Animate/Services/Stores/States/DebuggerState.cs |
| serialization | Serializable | 379 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Assistant.Conversation.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/CredentialsContext.cs |
| architecture | ScriptableObject | 10 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Modules/Unity.AI.Generators.UI/Utilities/AssetUndoManager.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Modules/Unity.AI.Image/Components/GenericInspector/GenericInspector.cs |
| architecture | Provider-typed members | 40 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Acp/AcpProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/CodeAnalyze/CSharpFixProvider.cs |
| architecture | Registry-typed members | 16 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Acp/AcpSessionRegistry.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Markup/LinkHandlerRegistry.cs |
| architecture | Factory-typed members | 9 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Acp/AssistantProviderFactory.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/AssetGenerators/UI/AssetPreviewFactory.cs |
| events | UnityEvent | 0 |  |
| events | C# event | 0 |  |
| editor | EditorWindow | 33 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Integrations/Sample/SampleWindow.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/InternalBridge/ConsoleUtils.cs |
| editor | SettingsProvider | 43 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/UI/AssistantUISettingsProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/UI/Scripts/AssistantProjectSettingsProvider.cs |
| editor | PropertyDrawer | 0 |  |
| threading | async/await | 2990 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Assistant.Conversation.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Assistant.cs |
| threading | Task | 79 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/Assistant.Conversation.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ai.assistant-2.23.0-pre.2/package/Editor/Assistant/GraphRefreshPostprocessor.cs |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Restricted.
- Publication decision: metadata-and-link-only.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
