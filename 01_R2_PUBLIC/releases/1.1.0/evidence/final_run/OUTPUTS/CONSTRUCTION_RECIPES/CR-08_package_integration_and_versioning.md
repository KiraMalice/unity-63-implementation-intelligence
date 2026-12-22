# CR-08 Package integration and version decisions for Unity 6.3

Status: DOCUMENTED_ONLY (based on baseline reconciliation + validation project resolution evidence).
Target: Unity 6000.3.28f1.

## Rules derived from the corpus
1. Match corpus scope versions where the corpus is the reference (pipeline 1.2.0, collab-proxy 2.14.0,
   visualscripting 1.9.12, inputsystem 1.20.1, timeline 1.8.13, URP 17.3.0, test-framework 1.6.0 all resolved
   cleanly in the validation project at 6000.3.28f1).
2. Pipeline 1.2.0 does NOT bring test-framework; install test-framework explicitly when running tests.
3. Respect define constraints: UIELEMENTS_CONTROLS_SPLIT/PRESENT gates most AI-package Editor assemblies;
   ASSISTANT_INTERNAL gates sample integrations; TEST_FRAMEWORK gates rider test callbacks.
4. Editor-only packages (collab-proxy, pipeline, rider) never ship to player; keep them in Editor-only asmdefs.
5. Rights: Restricted scopes are metadata-and-link-only for publication; do not copy source into distributables.

## Validation approach
- unity package commands (6-command group) for install/inspect; check manifest.json after resolution.

## Failure cases
- Version drift between declared dependency and resolved scope (newtonsoft 3.2.1 declared vs 3.2.2 scope) — record,
  do not silently assume equivalence.
