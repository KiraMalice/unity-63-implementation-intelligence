# Deepened analysis — com.unity.burst 1.8.31 (priority 4)

Supersedes the initial reference. Grounded in fresh scan (79 .cs files in distribution; 40 assemblies incl. compiler
toolchain; 34,159 API members) plus targeted reading of the menu/options surface.

## Traced workflow W1 — Burst compilation options via Jobs menu

Trigger: user opens Jobs > Burst in the Editor menu bar, or reads options at compile time.

1. Entry point: Unity.Burst.Editor.BurstMenu, internal static class (Editor/BurstMenu.cs:12-14).
2. Menu items registered with [MenuItem] and priority 1:
   - "Jobs/Burst/Enable Compilation" toggles BurstEditorOptions.EnableBurstCompilation through ChangeOptionSafely
     (lines 26-30). The validate overload calls Menu.SetChecked from BurstEditorOptions.EnableBurstCompilation and returns
     BurstCompilerService.IsInitialized — i.e. the menu is only actionable once the Burst compiler service is initialized
     (lines 32-37).
   - "Jobs/Burst/Safety Checks/Off|On|Force On" set BurstEditorOptions.EnableBurstSafetyChecks /
     ForceEnableBurstSafetyChecks and manually synchronize the three check states via Menu.SetChecked (lines 42-75).
     Validate overloads gate on BurstCompilerService.IsInitialized && BurstEditorOptions.EnableBurstCompilation.
   - Additional items: Synchronous Compilation, Native Debug Mode Compilation, Show Timings, Open Inspector (constants,
     lines 16-24).
3. ChangeOptionSafely wraps mutations (definition in the same file) — the option changes feed Burst's compilation pipeline;
   the actual JIT compilation is native/engine side (BurstCompilerService bridge), not in this managed code.

State/ownership: BurstEditorOptions static options; BurstCompilerService native bridge initialization gates availability.

Evidence: DIRECTLY_OBSERVED, Editor/BurstMenu.cs:1-75, registry distribution com.unity.burst-1.8.31/package.

## Architecture deepening

- The distribution ships the full Burst compiler toolchain as managed assemblies: Burst.Compiler.IL, Unity.Burst.Cecil
  (+ Mdb/Pdb/Rocks), Grpc.Core.Api, protobuf, Microsoft.Experimental.Collections, Smash — compilation is orchestrated
  managed-side and handed to the native Burst runtime.
- 60 native binaries in scope (LLVM-based compiler components) — the native boundary is the actual code generation.
- zzzUnity.Burst.CodeGen namespace partition indicates code-generation assembly ordering.

## Boundary

- Burst-compiled job execution, safety-check runtime enforcement, and native code emission are engine/native side;
  this package's managed surface is options, menus, inspector, and the compiler orchestration bridge.
