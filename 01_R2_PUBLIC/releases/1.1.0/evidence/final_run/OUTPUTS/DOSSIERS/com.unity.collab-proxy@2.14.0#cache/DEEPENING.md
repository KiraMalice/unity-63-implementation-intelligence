# Deepened analysis — com.unity.collab-proxy 2.14.0 (priority 2)

Supersedes the initial reference. Grounded in fresh scan (925 .cs files in distribution, 7 editor assemblies) plus
targeted reading of the package entry point.

## Traced workflow W1 — Package entry registration at domain load

Trigger: domain load in any Editor project where the package is installed.

1. Entry point: static constructor of Unity.PlasticSCM.Editor.PackageEntryPoint, [InitializeOnLoad], internal static class
   (Editor/PackageEntryPoint.cs:11-13).
2. UnityAssemblyLocationProvider.Register() — registers the assembly location provider used by the Plastic SCM bridge
   (line 15).
3. EditorDispatcher.InitializeMainThreadIdAndContext(Thread.CurrentThread.ManagedThreadId, SynchronizationContext.Current)
   — captures the Editor main thread id and synchronization context once, so later proxy operations can marshal back to
   the main thread (lines 17-20). This is the package's central threading contract: PlasticSCM operations run off the
   main thread and use this dispatcher to return to it.
4. ProcessHubCommand.Initialize() — initializes hub command processing (line 22).
5. UVCSPlugin.InitializeIfNeeded() and CloudDrivePlugin.InitializeIfNeeded() — conditionally initialize the Unity Version
   Control System plugin and Cloud Drive plugin (lines 24-25).

State/ownership: all static; re-initialized each domain load. No disposal path in the entry point itself.

Evidence: DIRECTLY_OBSERVED, Editor/PackageEntryPoint.cs:11-27, registry distribution com.unity.collab-proxy-2.14.0/package.

## Architecture deepening

- 7 editor assemblies, all Editor-only; 43,134 API members indexed, dominated by unityplastic (Plastic SCM client library)
  and Unity.Plastic.Antlr3.Runtime, plus vendored log4net, Onigwrap, TextMateSharp and Newtonsoft.Json.
- Menu surface: UVCSMenuItem.cs exposes Unity Version Control menu commands (workflow catalogue rows).
- HierarchyExtensions.cs and DiffMergeColorThemeSetter.cs add editor integration hooks (InitializeOnLoad).
- Rights: Restricted; publication metadata-and-link-only.

## Boundary

- The PlasticSCM server protocol and cloud services are not in this package; this is the Editor-side bridge only.
- No runtime (player) code: the package never ships into a build.
