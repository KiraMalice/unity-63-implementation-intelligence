# Deepened analysis — com.unity.dt.app-ui 2.2.4 (priority 6)

Supersedes the initial reference. Grounded in fresh scan (627 .cs files incl. 233 test files, 18 asmdefs, 2,601 API
members, 134 doc files, 123 uxml/99 uss assets) plus targeted reading of the setup class.

## Traced workflow W1 — App UI Editor setup hook (and an honest empty result)

1. Entry point: Unity.AppUI.Editor.AppUISetup, [InitializeOnLoad] public static class (Editor/AppUISetup.cs:9-11).
2. The static constructor body is currently empty with the comment "nothing for now", while the class doc says the class
   is used to add App UI shaders to the GraphicsSettings PreloadedShaders list (lines 5-14). The documented intent and
   the current implementation diverge — recorded as a version-specific fact, not a defect claim.
   Evidence: DIRECTLY_OBSERVED, Editor/AppUISetup.cs:1-17.
3. The real Editor-side integration lives elsewhere: AppUI.cs:24 (InitializeOnLoad), AIAgentExtension.cs:11
   (InitializeOnLoad — App UI exposes an AI agent extension point), AppUISettingsProvider.cs:39 (SettingsProvider),
   NavigationGraphWindow.cs:26 and DevToolsWindow.cs:15 (MenuItem windows).

## Architecture deepening

- 18 asmdefs across runtime controls, theming, and Editor tooling; heavy UI Toolkit asset payload (123 .uxml, 99 .uss).
- 233 test .cs files in-distribution: Phase 4 prioritizes this package for test-contract mapping.
- AIAgentExtension.cs indicates App UI participates in the Editor AI agent extension surface (interaction with
  com.unity.ai.assistant tool registration — cross-package hypothesis queued for Phase 5).

## Boundary

- Runtime controls are managed UI Toolkit extensions; no native boundary of note. Rendering of controls is engine UI
  Toolkit side.
