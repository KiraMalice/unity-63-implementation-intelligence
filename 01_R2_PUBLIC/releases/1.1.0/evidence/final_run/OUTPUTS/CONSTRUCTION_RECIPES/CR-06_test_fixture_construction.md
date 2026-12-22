# CR-06 Test fixture construction and execution

Status: TESTED — asmdef + 6 tests compiled and executed via unity command test run (EXP-04, 2026-12-22).
Target: Unity 6000.3.28f1; test-framework 1.6.0; ext.nunit 2.0.5.

## Verified fixture recipe
1. Folder Assets/Tests/EditMode (or any) with Experiments.Tests-style asmdef:
   - references: UnityEngine.TestRunner, UnityEditor.TestRunner
   - overrideReferences: true; precompiledReferences: nunit.framework.dll
   - defineConstraints: UNITY_INCLUDE_TESTS; includePlatforms: Editor (for EditMode)
   - autoReferenced: false
2. Write [Test] methods with NUnit Assert.That constraints.
3. Execute: unity command test run --mode editor --filter <name> --save true --timeout 300 --project-path <p>
   (the --save flag is required when scenes have unsaved changes; observed).
4. Poll/test status for async runs; check zero-match filters before accepting results.

## Truthful labeling rules (master task)
- discovery != inspection != execution != pass. Record framework version, Editor version, command, filter, counts.

## Fixture preserved
Unity_6_3_Validation_Project/Assets/Experiments/Tests/ (asmdef + test source).
