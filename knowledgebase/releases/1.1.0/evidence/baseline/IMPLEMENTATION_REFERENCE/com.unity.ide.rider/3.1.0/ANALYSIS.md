# com.unity.ide.rider 3.1.0 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): Documentation~=7; Rider=96
- C# source files in distribution: 43.
- Managed assemblies in this package: 1 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| JetBrains.Rider.PathLocator | 1.0.12.0 | Rider/Editor/JetBrains.Rider.PathLocator.dll | 21 | 8 | 81 | REC-0f2a989d066158a3 |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 2 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package/Rider/Editor/RiderScriptEditor.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package/Rider/Editor/UnitTesting/CallbackInitializer.cs |
| initialization | RuntimeInitializeOnLoadMethod | 0 |  |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 0 |  |
| serialization | SerializeReference | 0 |  |
| serialization | Serializable | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package/Rider/Editor/UnitTesting/TestEvent.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package/Rider/Editor/Util/SerializableVersion.cs |
| architecture | ScriptableObject | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package/Rider/Editor/UnitTesting/TestsCallback.cs |
| architecture | Provider-typed members | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package/Rider/Editor/ProjectGeneration/AssemblyNameProvider.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package/Rider/Editor/ProjectGeneration/FileIOProvider.cs |
| architecture | Registry-typed members | 0 |  |
| architecture | Factory-typed members | 0 |  |
| events | UnityEvent | 0 |  |
| events | C# event | 0 |  |
| editor | EditorWindow | 0 |  |
| editor | SettingsProvider | 3 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.rider-3.1.0/package/Rider/Editor/PluginSettings.cs |
| editor | PropertyDrawer | 0 |  |
| threading | async/await | 0 |  |
| threading | Task | 0 |  |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Attribution required.
- Publication decision: include-with-notices.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
