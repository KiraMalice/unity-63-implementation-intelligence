# Deepened analysis — com.unity.ide.rider 3.1.0 (priority 8)

Supersedes the initial reference. Grounded in fresh scan (43 .cs files, 1 editor assembly, 81 API members) plus targeted
reading of the test callback initializer.

## Traced workflow W1 — Rider test runner callback registration

Trigger: domain load in an Editor project where the Rider package is active and TEST_FRAMEWORK is defined.

1. Entry point: Packages.Rider.Editor.UnitTesting.CallbackInitializer, [InitializeOnLoad], whole file wrapped in
   #if TEST_FRAMEWORK (Rider/Editor/UnitTesting/CallbackInitializer.cs:1-15).
2. Static constructor: if CallbackData.instance.isRider, create a TestRunnerApi ScriptableObject instance and register a
   TestsCallback instance with order 0:
   ScriptableObject.CreateInstance<TestRunnerApi>().RegisterCallbacks(ScriptableObject.CreateInstance<TestsCallback>(), 0).
3. Lifetime observation: the TestRunnerApi instance is created via CreateInstance and not explicitly destroyed in this
   file; registration survives as long as the created object lives. Whether the API instance is cached elsewhere or
   collected is UNKNOWN from this file alone (labeled; not inferred from the pattern).
4. Effect: Rider receives test-runner callbacks (start/finish/result events) through the Unity Test Framework API.

Evidence: DIRECTLY_OBSERVED, Rider/Editor/UnitTesting/CallbackInitializer.cs:1-15, registry distribution
com.unity.ide.rider-3.1.0/package.

## Architecture deepening

- PluginSettings.cs:26 SettingsProvider — Rider settings surface.
- RiderScriptEditor.cs:18 InitializeOnLoad — script editor integration.
- Small, focused package: 21 types, 8 public types; its role is Editor IDE integration, not runtime.

## Rights note

- Attribution required; publication include-with-notices (baseline rights matrix).
