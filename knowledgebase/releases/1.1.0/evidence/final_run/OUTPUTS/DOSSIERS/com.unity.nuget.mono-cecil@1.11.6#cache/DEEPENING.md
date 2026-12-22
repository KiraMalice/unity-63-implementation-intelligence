# Deepened analysis — com.unity.nuget.mono-cecil 1.11.6 (priority 10)

Contract-level deepening (binary distribution; 1 .cs file in distribution, 4 assemblies, 650 types, 5,710 API members).
No decompilation: rights matrix prohibits/restricts; Phase 2B eligibility zero.

- Role in corpus: Mono.Cecil is the IL/metadata manipulation library used by Editor tooling. In this corpus it is a
  declared dependency of com.unity.ai.assistant (1.11.5) and is consumed by code-generation and assembly-analysis
  workflows (STRONGLY_INFERRED from dependency declarations and API index; the exact consumer call sites are in
  ai.assistant's Unity.AI.Generators.IO assemblies).
- Public surface: AssemblyDefinition, ModuleDefinition, TypeDefinition, MethodDefinition and the reader/writer API —
  the standard Cecil model. Exact signatures resolve through the lossless API index
  (API_INDEX/PACKAGE_PARTITIONS/com.unity.nuget.mono-cecil_1.11.6.jsonl).
- Version note: ai.assistant declares 1.11.5 while the corpus scope is 1.11.6 — the resolved version in the captured
  project is the scope version; no behavior difference claim is made (UNKNOWN without comparison).
