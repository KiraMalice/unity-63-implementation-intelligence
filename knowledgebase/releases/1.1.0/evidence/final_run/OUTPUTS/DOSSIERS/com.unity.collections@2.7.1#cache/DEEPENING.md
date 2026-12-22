# Deepened analysis — com.unity.collections 2.7.1 (priority 9)

Supersedes the initial reference. Grounded in fresh scan (174 .cs files incl. 86 test files, 10 asmdefs, 1,157 test
attributes observed in baseline) plus targeted reading of the leak-detection switcher.

## Traced workflow W1 — Environment-driven native leak detection mode

Trigger: domain load with environment variable UNITY_JOBS_NATIVE_LEAK_DETECTION_MODE set.

1. Entry point: CLILeakDetectionSwitcher.SetLeakDetectionModeFromEnvironment, [InitializeOnLoadMethod]
   (Unity.Collections.Editor/CLILeakDetectionSwitcher.cs:8-10). Note: the class itself is internal-to-assembly default
   (no access modifier shown) in the global namespace.
2. Reads the environment variable; maps "0" -> NativeLeakDetectionMode.Disabled, "1" -> Enabled,
   "2" -> EnabledWithStackTrace (lines 12-27).
3. Invalid values produce Debug.LogWarning with the allowed values; a valid value logs the resulting mode (lines 28-33).
4. This lets CLI/CI runs configure native job leak detection without Editor settings — directly relevant to
   reproducible test environments (Phase 3/4 use).

Evidence: DIRECTLY_OBSERVED, Unity.Collections.Editor/CLILeakDetectionSwitcher.cs:1-40, registry distribution
com.unity.collections-2.7.1/package.

## Architecture deepening

- JobsMenu.cs:14 SettingsProvider — Jobs settings surface (leak detection, safety checks options live here).
- 10 asmdefs: Unity.Collections, Unity.Collections.Tests, Unity.Collections.Editor, low-level ILSupport, and benchmark
  assemblies; the baseline API index shows 8 public API members because most of the package is generic struct types
  whose members are captured in the type index rather than the member count heuristic.
- 86 test .cs files and the 1,157 observed test attributes make this a primary Phase 4 execution target: the collections
  test suite is self-contained and a good candidate for actual test execution in the validation project.

## Boundary

- Native container allocation tracking, Burst-compiled job execution, and memory leak detection enforcement are
  engine/native side; the managed surface is the container types, allocators, and Editor options.
