# Deepened analysis — com.unity.pipeline 1.2.0 (priority 3)

Supersedes the initial reference. Grounded in fresh scan (347 .cs files, 7 asmdefs, 53,672 API members incl. vendored
Roslyn) plus targeted reading of the server startup path.

## Traced workflow W1 — HTTP/protocol server lifecycle across domain reloads

Trigger: Editor load or script reload in a project with com.unity.pipeline installed.

1. Entry point: static constructor of Unity.Pipeline.Editor.PipelineServerStartup, [InitializeOnLoad]
   (Editor/EditorPipelineStartup.cs:22-27). On Unity 6.5+ it also carries [NoAutoStaticsCleanup] so the static owner
   survives that cleanup phase.
2. CodeLoadCount is incremented in SessionState ("Unity.Pipeline.CodeLoadCount") — a per-Editor-session counter of script
   loads (1 on first load, +1 per reload; resets on Editor restart). Written once per load on the main thread, documented
   safe to read from any thread (lines 55-60, 74-77).
3. Compilation.RoslynCompilationService.SnapshotProjectDefines() runs while guaranteed on the main thread, so a background
   compile fired before any main-thread parse does not run with an empty define set (wrong #if branches) (lines 62-65).
4. Early-out when not the main process: AssetImportWorker processes do not start a server (lines 67-69,
   EditorProcessInfo.IsMainProcess()).
5. The server instance is held in a static field m_Server with public property Server (null when stopped); a static owner
   is deliberate: it survives domain reloads cleanly because [InitializeOnLoad] re-creates it, whereas a ScriptableObject
   lifetime does not track the server across editor events (class doc comment, lines 15-22).
6. Port persistence: SessionState key "Unity.Pipeline.LastAutoAssignedPort" stores the last auto-assigned port so a script
   reload re-tries it first and the port does not move (lines 63-67 of field comments).
7. PipelineProtocolTransport (s_ProtocolTransport) runs beside the HTTP server over the same executor and token, null when
   stopped (lines 47-50).
8. Menu placement: Window > Pipeline at MenuPriority 3030 (end of the tools group, General 3000 ... XR 3024); test-only
   items at +100 (lines 30-36).

Evidence: DIRECTLY_OBSERVED, Editor/EditorPipelineStartup.cs:1-90, registry distribution com.unity.pipeline-1.2.0/package.

## Architecture deepening

- 6-7 assemblies including vendored UnityPipeline.Microsoft.CodeAnalysis* (Roslyn) and UnityPipeline.System.* facades —
  the package embeds its own compiler tooling for the in-Editor compile service and script evaluation.
- EditorDialogStateMirror.cs mirrors dialog state (InitializeOnLoad); EditorMethodReloadWatcher.cs watches method reloads
  (two InitializeOnLoad hooks).
- EditorPipelineSettingsProvider.cs (SettingsProvider) and EditorPipelineConfigEditor.cs (CustomEditor) provide the
  Project Settings surface; config is authored in UserSettings/ and is explicitly never an asset (class doc).
- This is the package that exposes the local HTTP API the Unity CLI drives (Phase 3 of this run uses it).

## Boundary

- The server is local-only by design; the package does not implement cloud build execution itself (that is Unity Build
  Automation via cloud services).
