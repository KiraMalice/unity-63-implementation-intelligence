# Cross-package workflow: Editor extension and tool registration

Goal: understand how Editor-side packages hook into the Editor, and how to build the same integrations.

Packages involved: com.unity.pipeline 1.2.0, com.unity.collab-proxy 2.14.0, com.unity.ai.assistant 2.23.0-pre.2,
com.unity.burst 1.8.31, com.unity.visualscripting 1.9.12, com.unity.dt.app-ui 2.2.4, engine Editor APIs.

## The shared mechanism: [InitializeOnLoad] static owners

Every high-priority Editor package in the corpus registers at domain load with a static constructor plus
[InitializeOnLoad]:

- com.unity.pipeline: PipelineServerStartup static ctor -> CodeLoadCount via SessionState, define snapshot,
  main-process check, HTTP server start (EditorPipelineStartup.cs:22+). Class doc states the design reason: a static
  owner survives domain reloads cleanly because [InitializeOnLoad] re-creates it; a ScriptableObject lifetime does not
  track the server across editor events.
- com.unity.collab-proxy: PackageEntryPoint static ctor -> UnityAssemblyLocationProvider.Register(),
  EditorDispatcher.InitializeMainThreadIdAndContext(...), ProcessHubCommand.Initialize(), plugin init
  (Editor/PackageEntryPoint.cs:11-27).
- com.unity.ai.assistant: AssistantProtocolInitializer static ctor -> RegisterToolsAsCapabilities() + SetupDelegates()
  (Editor/Assistant/AssistantProtocolInitializer.cs:14-21).
- com.unity.burst: BurstMenu registers Jobs/Burst menu items with validate overloads gating on
  BurstCompilerService.IsInitialized (Editor/BurstMenu.cs:12-75).
- com.unity.ide.rider: CallbackInitializer (TEST_FRAMEWORK-gated) registers TestsCallback with TestRunnerApi
  (Rider/Editor/UnitTesting/CallbackInitializer.cs:1-15).

## Verified behavior (live)

- EXP-03 verified the domain-reload persistence contract: [InitializeOnLoad] static ctor re-ran across reloads and
  SessionState persisted (counter reached 2). VERIFIED_BY_TEST.
- EXP-04 verified PipelineServerStartup.Server is non-null in a live Editor (server lifecycle observable). VERIFIED_BY_TEST.

## Construction guidance

Use recipe CR-05 (InitializeOnLoad registration) and CR-01 (Editor window/menu integration). Keep registration
idempotent across reloads; persist cross-reload state in SessionState (per-session) or EditorUserSettings/asset
(per-user/per-project), never in bare statics you expect to survive reloads.

## Ownership and cleanup boundaries

- Static registrations re-create each domain load; there is no unregister path in the entry points themselves.
  Long-lived resources (Pipeline server, dispatcher context) are re-established, not torn down, on reload.
- EditorDispatcher captures the main thread id/context once per load; code running off the main thread must marshal
  back through it (collab-proxy pattern).

Evidence: DIRECTLY_OBSERVED (source, exact versions) + VERIFIED_BY_TEST (EXP-03/04).
