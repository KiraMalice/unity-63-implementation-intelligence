# Deepened analysis — com.unity.visualscripting 1.9.12 (priority 7)

Supersedes the initial reference. Grounded in fresh scan (1583 .cs files, 9 asmdefs, 4,183 API members, 372 doc files)
plus the Phase 2 entry-point scan.

## Entry-point surface (source-scanned)

- SettingsProvider hooks: EditorPreferencesProvider.cs:7 and ProjectSettingsProvider.cs:7 — Visual Scripting registers
  both an Editor Preferences provider and a Project Settings provider.
- MenuItem hooks: AssetBundleCreator.cs:11 (asset bundle export for graphs) and BoltProduct.cs:66 (product/about panel).
- CustomEditor hooks: LudiqBehaviourEditor.cs:5 and LudiqScriptableObjectEditor.cs:5 — graph-bearing components get
  custom inspectors (the Bolt/Ludiq lineage is visible in the namespaces).
- 48 workflow rows total in WORKFLOW_CATALOGUE.csv for this package.

## Architecture deepening

- 9 asmdefs: the package mixes Bolt core, Ludiq core utilities, and Editor graph machine code generation. Graph
  compilation produces generated C# that is compiled by the Editor's Roslyn stack — the runtime behavior of a graph is
  therefore generated code, not interpretation (STRONGLY_INFERRED from asmdef structure and doc set; direct proof
  requires reading the codegen assemblies, queued).
- 3 editor-side assemblies of 4 total: the package is Editor-dominant; runtime support assemblies carry the graph
  machine execution support.

## Evidence status and gaps

- Hooks above: DIRECTLY_OBSERVED (source scan, registry distribution com.unity.visualscripting-1.9.12/package).
- Full trigger-to-completion trace of "graph -> generated C# -> compiled unit" is HYPOTHESIS until traced; queued for
  the cross-package workflow batch (Phase 5) with live Editor experiments (Phase 3).
