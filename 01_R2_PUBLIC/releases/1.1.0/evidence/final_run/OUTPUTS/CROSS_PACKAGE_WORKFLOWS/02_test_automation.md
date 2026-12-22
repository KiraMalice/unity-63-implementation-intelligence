# Cross-package workflow: Test automation and IDE integration

Packages: com.unity.test-framework 1.6.0, com.unity.ext.nunit 2.0.5, com.unity.pipeline 1.2.0 (test commands),
com.unity.ide.rider 3.1.0, com.unity.ide.visualstudio 2.0.26, com.unity.collections 2.7.1 (test suite exemplar).

## How the pieces connect

1. ext.nunit provides the NUnit.Framework assembly set (916 types) that all test code compiles against.
2. test-framework provides UnityEngine.TestTools + the runner API (TestRunnerApi, callbacks, adapters).
3. Pipeline 1.2.0 exposes test commands over HTTP: unity command test run/list/status/cancel (verified present in the
   command catalogue of the live Editor).
4. IDE packages adapt results back: Rider's CallbackInitializer registers TestsCallback with a TestRunnerApi instance
   when TEST_FRAMEWORK is defined and Rider is detected (source-traced); ide.visualstudio ships TestAdaptor/
   TestResultAdaptor/TestRunnerApiListener/TestStatusAdaptor (source tree observed).
5. Pipeline 1.2.0 no longer depends on test-framework (release note); the validation project installs it explicitly —
   verified in the manifest.

## Verified behavior (live)

- EXP-04: a purpose-built test assembly (Experiments.Tests) compiled in the exact target Editor and ran 6/6 tests
  through unity command test run --mode editor. The execution path exercises ext.nunit + test-framework + Pipeline
  test commands together. VERIFIED_BY_TEST.
- Test asmdef pattern verified: references UnityEngine.TestRunner + UnityEditor.TestRunner, overrideReferences with
  nunit.framework.dll, defineConstraints UNITY_INCLUDE_TESTS, Editor-only platform.

## Failure-path evidence

- test run refuses when scenes have unsaved changes unless --save true is passed (observed parameter contract).
- Zero-match filters and truncated outputs must be checked before accepting a result (per master task; harness note).

Construction guidance: recipe CR-06 (test fixture construction).
