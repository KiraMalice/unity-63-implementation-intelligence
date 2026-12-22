# Deepened analysis — com.unity.ai.assistant 2.23.0-pre.2 (priority 1)

This deepening supersedes the initial reference at Unity_6_3_Implementation_Intelligence/IMPLEMENTATION_REFERENCE/com.unity.ai.assistant/2.23.0-pre.2/ANALYSIS.md and is grounded in a fresh scan of the exact-version registry distribution (2057 .cs files, 41 asmdefs) plus targeted reading of entry-point sources.

## Traced workflow W1 — Editor tool registration at domain load

Trigger: Unity domain reload in the Editor (any script compile, project open, or entering/exiting Play mode with reload).

1. Entry point: static constructor of Unity.AI.Assistant.Editor.AssistantProtocolInitializer, marked [InitializeOnLoad]
   (Editor/Assistant/AssistantProtocolInitializer.cs:14-20).
2. The static constructor calls RegisterToolsAsCapabilities() then SetupDelegates() (lines 17-21).
3. RegisterToolsAsCapabilities() builds a HashSet of 24 excluded tool IDs (Unity.GameObject.CreateGameObject,
   Unity.GameObject.ManagePrefab, Unity.GameObject.AddComponent, Unity.GameObject.RemoveGameObject,
   Unity.GameObject.RemoveComponent, Unity.GameObject.SetComponentProperty, Unity.GameObject.ModifyGameObject,
   Unity.GameObject.ManageLayer, Unity.GameObject.ManageTag, Unity.AssetGeneration.CreateAnimatorControllerFromClip,
   Unity.AssetGeneration.EditAnimationClipTool, Unity.AssetGeneration.ConvertToMaterial,
   Unity.AssetGeneration.ConvertToTerrainLayer, Unity.AssetGeneration.ConvertSpriteSheetToAnimationClip,
   Unity.AudioClip.Edit, Unity.PackageManager.ExecuteAction, Unity.EnterPlayMode, Unity.ExitPlayMode,
   Unity.UIToolkitManager, Unity.FindFiles, Unity.FindProjectAssets, Unity.GetTextAssetContent,
   Unity.GetObjectData, Unity.FindSceneObjects) (lines 22-52).
4. It iterates ToolRegistry.FunctionToolbox.Tools, skips excluded IDs, converts each FunctionDefinition via
   ToFunctionsObject(), and registers it with Unity.AI.Assistant.Backend.CapabilityRegistry.RegisterFunction
   (lines 54-70).
5. Result: every non-excluded Assistant tool becomes a backend capability available to the Assistant chat/agent
   runtime for the Editor session.

State/ownership: registration is process-static and re-runs on every domain load; CapabilityRegistry owns the
registered capabilities. The static constructor pattern means no explicit teardown exists in this file — cleanup,
if any, lives in CapabilityRegistry or the socket layer (not proven here; labeled UNKNOWN pending further tracing).

Evidence: DIRECTLY_OBSERVED, source scan + file read, Editor/Assistant/AssistantProtocolInitializer.cs:14-70,
registry distribution com.unity.ai.assistant-2.23.0-pre.2/package.

## Architecture deepening

- 41 asmdefs split Editor/runtime/toolkit concerns: Unity.AI.Assistant.Editor references Bridge, Agent.Dynamic.Extension,
  Toolkit.Accounts/Async/Chat/Asset, Runtime, Tracing; Unity.AI.Search.Editor additionally references Unity.InferenceEngine
  and HFDownloader (local Hugging Face model download); Unity.AI.Generators.* family handles asset generation with
  GUID-based references to external assemblies.
- Define constraint pattern: nearly all Editor assemblies use !UIELEMENTS_CONTROLS_SPLIT || UIELEMENTS_CONTROLS_PRESENT,
  i.e. they require UI Elements controls to be present/split appropriately — a real compile-time integration boundary.
- Unity base usage: EditorWindow x27, AssetPostprocessor x13, ScriptableObject x8, SettingsProvider x2 — the package is
  overwhelmingly Editor-side; runtime surface is thin (Unity.AI.Animate.Motion.Runtime and Toolkit.Async).
- Dependencies declared in package.json: com.unity.nuget.newtonsoft-json 3.2.1, com.unity.modules.unitywebrequest,
  com.unity.modules.uielements, com.unity.2d.sprite, com.unity.mathematics 1.3.2, com.unity.nuget.mono-cecil 1.11.5.

## What this package does NOT do (boundary)

- It does not implement inference backends itself beyond Unity.InferenceEngine references; model execution is engine/Sentis side.
- Excluded tool IDs above show GameObject/asset-generation/play-mode tools are deliberately NOT registered as capabilities
  in this initializer — they are handled elsewhere (agent dynamic extension / Pipeline), not by this path.

Remaining unknowns: SetupDelegates() body, socket protocol layer, and where excluded tools get registered instead.
These are queued for Phase 3/4 experiments and deeper tracing; labeled HYPOTHESIS/UNKNOWN until then.
