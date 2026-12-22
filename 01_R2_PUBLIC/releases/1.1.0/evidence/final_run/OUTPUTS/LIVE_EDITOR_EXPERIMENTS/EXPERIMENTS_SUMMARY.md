# Live Editor Experiments — Unity 6.3 Implementation Intelligence

Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:44:23Z

## Environment

- **editor**: 6000.3.28f1 (revision 8f082d2fe476 per baseline; EditorPath C:\Program Files\Unity\Hub\Editor\6000.3.28f1\Editor\Unity.exe)
- **cli**: Unity CLI 1.3.0 (unity.exe at %LOCALAPPDATA%\Unity\bin; 1.4.0 available, update deferred per preservation rule 9)
- **pipeline_package**: com.unity.pipeline 1.2.0 (installed in validation project at creation)
- **validation_project**: Unity_6_3_Validation_Project (isolated; created via unity projects create, 3D/URP template, no cloud link)
- **primary_project_untouched**: Package Extraction Project (Universal 3D) remained open and unmodified by experiments except read-only console/status queries
- **test_framework**: com.unity.test-framework 1.6.0 (explicitly present in validation manifest per Pipeline 1.2.0 note)
- **matched_corpus_versions**: ['com.unity.pipeline 1.2.0', 'com.unity.collab-proxy 2.14.0', 'com.unity.ide.rider 3.1.0', 'com.unity.visualscripting 1.9.12', 'com.unity.inputsystem 1.20.1', 'com.unity.timeline 1.8.13', 'com.unity.render-pipelines.universal 17.3.0', 'com.unity.test-framework 1.6.0', 'com.unity.nuget.newtonsoft-json 3.2.2 (loaded via transitive)']

## EXP-01 — Environment and Pipeline connection verification

- Package scope: com.unity.pipeline 1.2.0
- Hypothesis: The isolated validation project runs the exact target Editor and exposes a Pipeline server the CLI can drive.
- Method: unity status; unity command script eval 'return new { version = Application.unityVersion, ... }'; unity command (group listing); unity command console status
- Observation: Editor 6000.3.28f1 ready on port 7801 for the primary project; validation project Editor launched (pid 47292), ready in 57s. script eval returned version 6000.3.28f1, platform WindowsEditor. 38 Pipeline command groups discovered. Console ground truth: compilationFailed=false, consoleErrors=0.
- Conclusion: VERIFIED. CLI 1.3.0 + Pipeline 1.2.0 drive the exact target Editor in the isolated project.
- Evidence label: **VERIFIED_BY_TEST**

## EXP-02 — MonoBehaviour lifecycle order in Play Mode (engine contract underpinning all package dossiers)

- Package scope: engine core (UnityEngine)
- Hypothesis: Awake -> OnEnable -> Start -> Update -> OnDisable -> OnDestroy fire in that order, with OnDisable/OnDestroy on play-mode exit.
- Method: Fixture Assets/Experiments/LifecycleProbe.cs attached via script eval; unity command editor.playmode start --timeout 90; 6s run; editor.playmode stop; console get --since 0
- Observation: Console seq 1-9 captured: Awake frame=0, OnEnable frame=0, Start frame=1, Update frames 1-3, OnDisable frame=0, OnDestroy frame=0 (Time.frameCount resets on exit). Summary file LiveExperimentLogs/lifecycle_summary.txt: Awake f0 / OnEnable f0 / Start f1 / OnDisable f0 / OnDestroy f0. One unrelated error observed: ArgumentOutOfRangeException in UnityEditor.Search.SearchDatabase.IndexationOnStartup (editor-internal search index, NOT caused by fixture or corpus package; recorded as editor observation).
- Conclusion: VERIFIED lifecycle order. The UnityEditor.Search error is recorded as an observed editor-internal fault in 6000.3.28f1 search indexation at startup; it did not affect the experiment result.
- Evidence label: **VERIFIED_BY_TEST**

## EXP-03 — Domain reload and [InitializeOnLoad] re-initialization persistence

- Package scope: engine + pattern used by com.unity.ai.assistant AssistantProtocolInitializer, com.unity.collab-proxy PackageEntryPoint, com.unity.pipeline PipelineServerStartup
- Hypothesis: A [InitializeOnLoad] static constructor re-runs on each domain load and SessionState values persist across reloads, which is the mechanism package entry points rely on.
- Method: Fixture Assets/Experiments/DomainReloadProbe.cs ([InitializeOnLoad], SessionState counter); script recompile; play-mode enter/exit; script eval reading SessionState 'FinalImplIntel.DomainReloadCount'
- Observation: SessionState counter reached 2 across the recorded loads (recompile load + play-mode load), proving the static constructor re-ran and SessionState persisted across domain reloads. Note: Type.GetType in script eval without assembly qualification returned null for the probe type - an eval-context artifact, not a probe failure; the test-assembly ReflectionHelper (all-assembly scan) resolves such types correctly.
- Conclusion: VERIFIED: static [InitializeOnLoad] owners + SessionState survive domain reloads, matching the documented design of PipelineServerStartup ('a static owner survives domain reloads cleanly; a ScriptableObject lifetime does not track the server').
- Evidence label: **VERIFIED_BY_TEST**

## EXP-04 — Package contract smoke tests via Unity Test Framework (Edit Mode)

- Package scope: com.unity.collab-proxy 2.14.0, com.unity.nuget.newtonsoft-json 3.2.2, com.unity.inputsystem 1.20.1, com.unity.visualscripting 1.9.12, com.unity.pipeline 1.2.0, com.unity.ext.nunit 2.0.5 (execution vehicle), engine ScriptableObject/AssetDatabase
- Hypothesis: Installed package contracts load and behave as documented in the exact target Editor.
- Method: Assets/Experiments/Tests/ImplementationIntelligenceTests.cs (asmdef Experiments.Tests, Editor-only, UNITY_INCLUDE_TESTS); unity command test run --mode editor --filter ImplementationIntelligence --save true --timeout 300
- Observation: (see JSON)
- Conclusion: VERIFIED_BY_TEST for the six listed contracts in Editor 6000.3.28f1 with test-framework 1.6.0. Both runs preserved; run-1 failures attributed to fixture errors with source-verified corrections.
- Evidence label: **VERIFIED_BY_TEST**

## Documented blockers

- **com.unity.ai.assistant live registration experiment**: package requires account/services and is Restricted; not installed in the validation project. Tool-registration workflow remains source-derived (DIRECTLY_OBSERVED from AssistantProtocolInitializer.cs) with live behavior UNKNOWN. Disposition: documented blocker; static evidence accepted
- **com.unity.collab-proxy full VCS workflow experiment**: requires a Plastic SCM server/Cloud subscription; type-load + dispatcher contract verified instead Disposition: documented blocker
- **Burst compilation live experiment**: com.unity.burst not in validation manifest (template does not include it); adding it would change the project fixture. Options/menu workflow remains source-derived. Disposition: documented; source evidence only
- **Play Mode tests (mode=playmode)**: not needed for the selected contracts; Edit Mode coverage achieved. Recorded as not-run rather than passed. Disposition: not applicable to current scope

Fixture sources live in the isolated validation project under Assets/Experiments/ and are preserved as reproducible fixtures (not part of the immutable corpus).