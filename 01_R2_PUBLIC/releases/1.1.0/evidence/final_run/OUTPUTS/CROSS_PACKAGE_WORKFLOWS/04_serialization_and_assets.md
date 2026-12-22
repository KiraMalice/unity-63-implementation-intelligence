# Cross-package workflow: Serialization, assets and GUID stability

Packages: com.unity.nuget.newtonsoft-json 3.2.2, com.unity.modules.jsonserialize, engine AssetDatabase/serialization,
com.unity.ai.assistant (protocol/config JSON), com.unity.pipeline (UserSettings config, explicitly not an asset).

## Verified behavior (live)

- EXP-04: ScriptableObject asset creation -> GUID -> ForceUpdate reimport -> GUID unchanged. VERIFIED_BY_TEST.
  This is the corpus-wide asset-reference stability contract: GUIDs survive reimport; path moves do not preserve GUID
  (standard Unity behavior; the test proves the reimport half).
- EXP-04: Newtonsoft.Json JsonConvert.SerializeObject(object) round-trip through the installed package assembly.
  VERIFIED_BY_TEST.

## Patterns observed in corpus source

- ai.assistant: Newtonsoft declared dependency; protocol/config serialization (dependency-declared; call sites not
  traced — labeled).
- pipeline: EditorPipelineConfig authored in UserSettings/ and explicitly never an asset (class doc) — a deliberate
  alternative to ScriptableObject persistence for Editor settings.
- asset-generation asmdefs (Unity.AI.Generators.*) use GUID references to external assemblies — asset/GUID wiring at
  the assembly level.

## Guidance

Recipes CR-02 (SO asset workflow) and CR-03 (JSON serialization). For Editor-only config prefer UserSettings-style
files (pipeline pattern) over assets when the data should not enter version control.
