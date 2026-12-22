# CR-01 Editor window and menu integration

Status: SOURCE_DERIVED_UNTESTED (pattern traced in corpus; not compiled in this run)
Target: Unity 6000.3.28f1. Evidence: com.unity.pipeline menu priorities (EditorPipelineStartup.cs:30-36),
com.unity.burst BurstMenu.cs:12-75, com.unity.dt.app-ui NavigationGraphWindow/DevToolsWindow MenuItems.

## Goal
Add a Window menu entry and a tool window that behaves correctly across domain reloads.

## Steps
1. Create an Editor folder assembly (asmdef with includePlatforms Editor) or place under Assets/Editor.
2. Define the window class deriving from EditorWindow with [MenuItem("Tools/My Tool", false, priority)]:
   - priority keeps items ordered; pipeline places its group at 3030 to sit after XR (3024) — mimic ordering intent.
   - Add a validate overload returning bool to grey out when preconditions fail (burst pattern: gate on service state).
3. OpenWindow<T>() from the menu handler.
4. For reload-safe state, persist in SessionState (per-session) or EditorUserSettings (per-user), never bare statics.

## Validation in Editor
- unity command script recompile; unity command console status must stay clean; open the window via menu or
  unity command editor window commands if exposed.

## Failure cases
- MenuItem priority collisions reorder menus; validate overloads that throw grey out silently; statics lose state on
  reload (EXP-03 demonstrates reload behavior).
