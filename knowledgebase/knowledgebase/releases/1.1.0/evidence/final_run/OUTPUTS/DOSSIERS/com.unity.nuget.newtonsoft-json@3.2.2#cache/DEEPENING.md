# Deepened analysis — com.unity.nuget.newtonsoft-json 3.2.2 (priority 11)

Contract-level deepening (binary distribution; 0 .cs files, 2 assemblies, 996 types, 8,635 API members).

- Role in corpus: JSON serialization for Editor tooling. Declared dependency of com.unity.ai.assistant (3.2.1) — the
  Assistant runtime/tooling serializes protocol and configuration data with it (STRONGLY_INFERRED from dependency
  declarations; call sites not traced, labeled).
- Public surface: Newtonsoft.Json namespace (JsonConvert, JsonSerializer, JObject/JToken DOM, attributes). Exact
  signatures resolve through API_INDEX/PACKAGE_PARTITIONS/com.unity.nuget.newtonsoft-json_3.2.2.jsonl.
- Third-party terms: Newtonsoft JSON license (MIT) governs redistribution; the Unity distribution wrapper adds no
  grant beyond it. Rights matrix: Restricted for Unity redistribution purposes — treat as metadata-and-link-only.
- No decompilation performed; nothing reconstructed.
