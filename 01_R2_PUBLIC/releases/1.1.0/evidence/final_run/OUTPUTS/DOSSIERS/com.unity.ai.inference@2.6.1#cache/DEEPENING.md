# Deepened analysis — com.unity.ai.inference 2.6.1 (priority 5)

Supersedes the initial reference. Grounded in fresh scan (1033 .cs files incl. 233 test files, 113 sample files,
2 managed assemblies + SourceGenerators; 4,677 API members) plus targeted reading of the analytics define manager.

## Traced workflow W1 — Analytics scripting-define management

Trigger: domain load / build target change in the Editor.

1. Entry point: Unity.InferenceEngine.Editor.Analytics.Import.AnalyticsDefineManager.Initialize,
   [InitializeOnLoadMethod] (Editor/Analytics/AnalyticsDefineManager.cs:24-26).
2. Reads EditorUserBuildSettings.selectedBuildTargetGroup -> NamedBuildTarget, then
   PlayerSettings.GetScriptingDefineSymbols(target) into a HashSet (lines 28-31).
3. CI path: if FORCE_SENTIS_ANALYTICS is present among defines, ensure SENTIS_ANALYTICS_ENABLED is added and return,
   skipping removal logic — CI pipelines inject FORCE_SENTIS_ANALYTICS into ProjectSettings.asset before Unity starts so
   analytics tests compile and are discovered during initial script compilation (lines 33-44).
4. Otherwise compile-time selection: #if FORCE_SENTIS_ANALYTICS -> enabled; #elif UNITY_2023_2_OR_NEWER &&
   ENABLE_CLOUD_SERVICES_ANALYTICS -> EditorAnalytics.enabled (user opt-out respected); #else disabled (lines 46-56).
5. If the desired state differs, the define set is rewritten via PlayerSettings.SetScriptingDefineSymbols (changed flag,
   lines 58+).

This is a concrete example of a package mutating project scripting defines at domain load — relevant to any
version-compatibility debugging of analytics-gated code.

Evidence: DIRECTLY_OBSERVED, Editor/Analytics/AnalyticsDefineManager.cs:1-60, registry distribution
com.unity.ai.inference-2.6.1/package.

## Architecture deepening

- Importer/editor surface: ONNXModelImporterEditor, LiteRTModelImporterEditor, SentisModelImporterEditor,
  TorchModelImporterEditor (CustomEditor inspectors over the model importers) and ModelAssetEditor — multi-format model
  support (ONNX, LiteRT, Sentis, Torch) with engine-side execution via Unity.InferenceEngine (Sentis lineage).
- 233 test .cs files and 113 sample files in the distribution make this the best-evidenced package for runtime behavior;
  Phase 4 test-contract mapping prioritizes it.
- SourceGenerators assembly present: compile-time code generation for model APIs.

## Boundary

- Model execution (ONNX runtime, LiteRT, GPU dispatch) is engine/native side; the managed surface is importer, asset
  wrappers, scheduler-facing API, and samples.
