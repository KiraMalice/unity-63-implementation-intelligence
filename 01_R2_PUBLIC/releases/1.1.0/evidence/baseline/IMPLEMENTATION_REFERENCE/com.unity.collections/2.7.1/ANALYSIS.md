# com.unity.collections 2.7.1 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): ApiUpdater~=1; DocCodeSamples.Tests=6; Documentation~=17; Unity.Collections=157; Unity.Collections.BurstCompatibilityGen=4; Unity.Collections.CodeGen=10; Unity.Collections.Editor=6; Unity.Collections.LowLevel.ILSupport=14; Unity.Collections.PerformanceTests=57; Unity.Collections.PerformanceTests.Internal=4; Unity.Collections.Tests=151; Unity.Collections.Tests.Playmode=6
- C# source files in distribution: 174.
- Managed assemblies in this package: 1 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| Unity.Collections.LowLevel.ILSupport | 0.0.0.0 | Unity.Collections.LowLevel.ILSupport/Unity.Collections.LowLevel.ILSupport.dll | 7 | 0 | 8 | REC-79b3063e1258a38d |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package/Unity.Collections.Editor/CLILeakDetectionSwitcher.cs |
| initialization | RuntimeInitializeOnLoadMethod | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package/Unity.Collections.CodeGen/JobReflectionDataPostProcessor.cs |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 0 |  |
| serialization | SerializeReference | 0 |  |
| serialization | Serializable | 23 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package/Unity.Collections/FixedList.gen.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package/Unity.Collections/FixedString.gen.cs |
| architecture | ScriptableObject | 0 |  |
| architecture | Provider-typed members | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package/Unity.Collections.CodeGen/JobsILPostProcessor.cs |
| architecture | Registry-typed members | 0 |  |
| architecture | Factory-typed members | 0 |  |
| events | UnityEvent | 0 |  |
| events | C# event | 0 |  |
| editor | EditorWindow | 0 |  |
| editor | SettingsProvider | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package/Unity.Collections.Editor/JobsMenu.cs |
| editor | PropertyDrawer | 0 |  |
| threading | async/await | 0 |  |
| threading | Task | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.collections-2.7.1/package/Unity.Collections.Tests/AllocatorCustomTests.cs |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Restricted.
- Publication decision: metadata-and-link-only.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
