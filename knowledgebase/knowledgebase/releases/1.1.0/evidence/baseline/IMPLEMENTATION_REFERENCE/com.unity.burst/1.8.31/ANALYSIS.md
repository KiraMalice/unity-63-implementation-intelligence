# com.unity.burst 1.8.31 — implementation reference (generated, evidence-linked)

Run impl-intel-20261221, Phase 04. Editor Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21T14:24:45Z.
Evidence basis: exact-version official Registry distribution (tarball SHA-256 verified by source-discovery run 20261221-180809) at UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package (relative).

## A. Composition

- Distribution downloaded and extracted: yes.
- Top-level folders (file counts): .Runtime=77; Documentation~=48; Editor=40; Runtime=115; Unity.Burst.CodeGen=24
- C# source files in distribution: 79.
- Managed assemblies in this package: 40 (scope rows; see BINARY_INTELLIGENCE table below).

## B. Assemblies

| assembly | version | scope relpath | types | public types | API members | record_id |
| --- | --- | --- | --- | --- | --- | --- |
| Burst.Backend | 1.0.0.0 | .Runtime/Burst.Backend.dll | 379 | 67 | 2545 | REC-9375a962daa3cfa4 |
| Burst.Compiler.IL | 1.0.0.0 | .Runtime/Burst.Compiler.IL.dll | 929 | 518 | 6548 | REC-6a829c2562b6bf39 |
| Google.Protobuf | 3.30.2.0 | .Runtime/Google.Protobuf.dll | 375 | 180 | 4063 | REC-faf0268b5dddb6c9 |
| Grpc.Core.Api | 2.0.0.0 | .Runtime/Grpc.Core.Api.dll | 101 | 62 | 644 | REC-9a8d0a8ec05591ed |
| Grpc.Net.Common | 2.0.0.0 | .Runtime/Grpc.Net.Common.dll | 22 | 3 | 55 | REC-ab89e2967b1dfeda |
| Microsoft.Bcl.AsyncInterfaces | 9.0.0.7 | .Runtime/Microsoft.Bcl.AsyncInterfaces.dll | 33 | 11 | 96 | REC-2ec6f9e1c13eb04c |
| Microsoft.Experimental.Collections | 1.0.6.0 | .Runtime/Microsoft.Experimental.Collections.dll | 33 | 9 | 188 | REC-c44548b1bcdff947 |
| Microsoft.Win32.Registry | 5.0.0.0 | .Runtime/Microsoft.Win32.Registry.dll | 18 | 0 | 33 | REC-72d8d849dafc69cc |
| Smash | 0.3.0.0 | .Runtime/Smash.dll | 8 | 7 | 75 | REC-66dfe5eda3172b23 |
| System.Buffers | 4.0.3.0 | .Runtime/System.Buffers.dll | 9 | 1 | 14 | REC-656551e58bfe3083 |
| System.Collections.Immutable | 8.0.0.0 | .Runtime/System.Collections.Immutable.dll | 215 | 45 | 1538 | REC-2cfef955d404d783 |
| System.Data.Common | 4.2.0.0 | .Runtime/System.Data.Common.dll | 3 | 0 | 0 | REC-9675ff624dccc507 |
| System.Diagnostics.StackTrace | 4.1.0.0 | .Runtime/System.Diagnostics.StackTrace.dll | 1 | 0 | 0 | REC-f144385c90b7aaab |
| System.Diagnostics.Tracing | 4.2.0.0 | .Runtime/System.Diagnostics.Tracing.dll | 7 | 1 | 34 | REC-06bb020956693d8c |
| System.Globalization.Extensions | 4.1.0.0 | .Runtime/System.Globalization.Extensions.dll | 3 | 0 | 0 | REC-82bc66514d19f44c |
| System.IO.Compression | 4.2.0.0 | .Runtime/System.IO.Compression.dll | 63 | 3 | 409 | REC-7621bcbff385815d |
| System.Memory | 4.0.1.2 | .Runtime/System.Memory.dll | 76 | 29 | 641 | REC-750814e856d014e6 |
| System.Net.Http | 4.2.0.0 | .Runtime/System.Net.Http.dll | 110 | 45 | 1043 | REC-cb5efd3f2d7e5141 |
| System.Net.Sockets | 4.2.0.0 | .Runtime/System.Net.Sockets.dll | 1 | 0 | 0 | REC-576ecf6caedb9f86 |
| System.Numerics.Vectors | 4.1.4.0 | .Runtime/System.Numerics.Vectors.dll | 11 | 2 | 154 | REC-2e338387e1e0a23d |
| System.Reflection.Metadata | 8.0.0.1 | .Runtime/System.Reflection.Metadata.dll | 532 | 263 | 3764 | REC-e14f1e2684365864 |
| System.Runtime.CompilerServices.Unsafe | 6.0.3.0 | .Runtime/System.Runtime.CompilerServices.Unsafe.dll | 6 | 1 | 48 | REC-663d6f73280c3898 |
| System.Runtime.Serialization.Primitives | 4.2.0.0 | .Runtime/System.Runtime.Serialization.Primitives.dll | 3 | 0 | 0 | REC-e392eaa94a098f96 |
| System.Security.Cryptography.Algorithms | 4.3.0.0 | .Runtime/System.Security.Cryptography.Algorithms.dll | 3 | 0 | 0 | REC-b4e82cab09843186 |
| System.Security.SecureString | 4.1.0.0 | .Runtime/System.Security.SecureString.dll | 1 | 0 | 0 | REC-c91eafb2f4e2767b |
| System.Threading.Channels | 9.0.0.7 | .Runtime/System.Threading.Channels.dll | 65 | 10 | 257 | REC-fb8f8cba88ab323e |
| System.Threading.Overlapped | 4.1.0.0 | .Runtime/System.Threading.Overlapped.dll | 3 | 0 | 0 | REC-ec64e5cac6864cb4 |
| System.Threading.Tasks.Extensions | 4.2.0.1 | .Runtime/System.Threading.Tasks.Extensions.dll | 26 | 15 | 115 | REC-d6f878ece7da1b64 |
| System.Xml.XPath.XDocument | 4.1.0.0 | .Runtime/System.Xml.XPath.XDocument.dll | 1 | 0 | 0 | REC-d6cf0d71e9eeb134 |
| Unity.Burst.Cecil | 0.11.6.0 | .Runtime/Unity.Burst.Cecil.dll | 347 | 178 | 4369 | REC-ac435a8f76ee5055 |
| Unity.Burst.Cecil | 0.11.6.0 | Unity.Burst.CodeGen/Unity.Burst.Cecil.dll | 347 | 178 | 4369 | REC-8a26a7c63a8c831c |
| Unity.Burst.Cecil.Mdb | 0.11.6.0 | .Runtime/Unity.Burst.Cecil.Mdb.dll | 42 | 30 | 344 | REC-2c8f2e253e29b65f |
| Unity.Burst.Cecil.Mdb | 0.11.6.0 | Unity.Burst.CodeGen/Unity.Burst.Cecil.Mdb.dll | 42 | 30 | 344 | REC-8fa5b1e48df3037a |
| Unity.Burst.Cecil.Pdb | 0.11.6.0 | .Runtime/Unity.Burst.Cecil.Pdb.dll | 246 | 6 | 975 | REC-09886fb553327ade |
| Unity.Burst.Cecil.Pdb | 0.11.6.0 | Unity.Burst.CodeGen/Unity.Burst.Cecil.Pdb.dll | 246 | 6 | 975 | REC-f7c1d6d6e57df6f1 |
| Unity.Burst.Cecil.Rocks | 0.11.6.0 | .Runtime/Unity.Burst.Cecil.Rocks.dll | 24 | 10 | 98 | REC-eaa69caf90ca011a |
| Unity.Burst.Cecil.Rocks | 0.11.6.0 | Unity.Burst.CodeGen/Unity.Burst.Cecil.Rocks.dll | 24 | 10 | 98 | REC-386544b55a3674f2 |
| Unity.Burst.Placeholder | 1.0.0.0 | .Runtime/Unity.Burst.Placeholder.dll | 2 | 1 | 0 | REC-00f69ee643325d8b |
| Unity.Burst.Unsafe | 4.0.5.0 | Unity.Burst.Unsafe.dll | 4 | 0 | 37 | REC-ef3a73f9842917a3 |
| bcl | 1.0.0.0 | .Runtime/bcl.exe | 51 | 12 | 286 | REC-3b1267383e66718b |

## C. Lifecycle / architecture / events pattern evidence (observed counts in distribution C# source)

Counts are lexical observations over the exact-version distribution source. They establish that a pattern occurs; they do not by themselves establish ordering guarantees or runtime behaviour (inferred at best).

| dimension | pattern | occurrences | example files (relative) |
| --- | --- | --- | --- |
| initialization | InitializeOnLoad | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Runtime/Editor/BurstLoader.cs |
| initialization | RuntimeInitializeOnLoadMethod | 7 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Runtime/BurstCompiler.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Unity.Burst.CodeGen/ILPostProcessing.cs |
| lifecycle | DefaultExecutionOrder | 0 |  |
| serialization | ISerializationCallbackReceiver | 0 |  |
| serialization | SerializeReference | 0 |  |
| serialization | Serializable | 2 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Runtime/Editor/BurstAssemblyDisable.cs |
| architecture | ScriptableObject | 2 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Editor/BurstPlatformAotSettings.cs |
| architecture | Provider-typed members | 8 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Editor/BurstDisassembler.Core.ARM64.cs; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Editor/BurstDisassembler.Core.cs |
| architecture | Registry-typed members | 0 |  |
| architecture | Factory-typed members | 0 |  |
| events | UnityEvent | 0 |  |
| events | C# event | 0 |  |
| editor | EditorWindow | 1 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Editor/BurstInspectorGUI.cs |
| editor | SettingsProvider | 7 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Editor/BurstPlatformAotSettings.cs |
| editor | PropertyDrawer | 0 |  |
| threading | async/await | 0 |  |
| threading | Task | 2 | UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.burst-1.8.31/package/Editor/BurstInspectorGUI.cs |

## D. Constraints and licensing

- Redistribution status (source-discovery classification): Restricted.
- Publication decision: metadata-and-link-only.
- This document contains no source code excerpts; only counts, paths, and metadata.

## E. Gaps

- Behavioural claims beyond lexical pattern occurrence are not made in this generated pass; deeper per-subsystem analysis requires targeted reading (batch follow-up).
- Upstream repository/tag/commit correspondence unverified (see PROVENANCE/PROVENANCE_GAPS.md).
