# Cross-package workflow: UPM dependency resolution in the captured corpus

Packages: all 93 IDs / 138 scopes; ARCHITECTURE_GRAPHS/PACKAGE_DEPENDENCY_GRAPH.json.

## What the graph shows

- 93 nodes with declared dependencies; edges typed upm_dependency with version constraints; dependencies outside the
  corpus scope set are annotated (editor built-ins/transitive).
- Scope identity preserved: multi-scope packages (e.g. com.unity.ext.nunit PackageCache + BuiltInPackages,
  com.unity.modules.* built-in scopes) remain separate rows linked to shared analysis.
- Version-matching observation: the validation project manifest matched corpus versions exactly for pipeline 1.2.0,
  collab-proxy 2.14.0, ide.rider 3.1.0, visualscripting 1.9.12, inputsystem 1.20.1, timeline 1.8.13, URP 17.3.0,
  test-framework 1.6.0 — the corpus versions are resolvable in the exact target Editor without conflict.

## Boundary facts

- Engine modules (com.unity.modules.*) declare version 1.0.0 and ship with the Editor; they are not Registry downloads.
- 19 Registry distributions were hash-verified in the accepted baseline; tarball contents are the TIER_A source of record.
- Built-in/editor-distributed scopes (TIER_C) keep distinct provenance from Registry-verified source.

## Guidance

Use the dependency graph + applicability CSV to answer "which package owns X" and "what works with what in 6.3"
without re-deriving. Recipe CR-08 for integration decisions.
