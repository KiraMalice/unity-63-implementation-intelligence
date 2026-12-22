# Implementation Dossier — com.unity.ide.visualstudio 2.0.26

- Scope: `com.unity.ide.visualstudio@2.0.26#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Attribution required` · Publication: `include-with-notices`
- Priority: 36 (computed_estimate, score 0.1500) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.ide.visualstudio` version `2.0.26`
- Display name: Visual Studio Editor
- Description: Code editor integration for supporting Visual Studio as code editor for unity. Adds support for generating csproj files for intellisense purposes, auto discovery of installations, etc.
- Unity version field: `2021.3`
- Dependencies declared: `com.unity.test-framework` 1.1.33
- Source availability: 47 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 9 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 47 · Types detected: 86 · Namespaces: 4

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.VisualStudio.Editor | - | Editor / - | - |



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 4:

| Attribute | File | Line |
|---|---|---|
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ide.visualstudio-2.0.26\package\Editor\VisualStudioEditor.cs | 21 |
| InitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ide.visualstudio-2.0.26\package\Editor\VisualStudioEditor.cs | 44 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ide.visualstudio-2.0.26\package\Editor\VisualStudioIntegration.cs | 19 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ide.visualstudio-2.0.26\package\Editor\Testing\TestRunnerApiListener.cs | 8 |

### Excerpt — InitializeOnLoadMethod (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.ide.visualstudio-2.0.26\package\Editor\VisualStudioEditor.cs)

```csharp
[InitializeOnLoadMethod]
		static void LegacyVisualStudioCodePackageDisabler()
		{
			// disable legacy Visual Studio Code packages
			var editor = CodeEditor.Editor.GetCodeEditorForPath("code.cmd");
			if (editor == null)
				return;

			if (editor is VisualStudioEditor)
				return;

			// only disable the com.unity.ide.vscode package
			var assembly = editor.GetType().Assembly;
			var assemblyName = assembly.GetName().Name;
			if (assemblyName != "Unity.VSCode.Editor")
				return;

			CodeEditor.Unregister(editor);
		}
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 0 files
- IDisposable implementations in 2 files
- Event declarations: 2
- Registration/dispatch call sites: 3
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 31
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 4
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x64, `.cs` x47, `.md` x4, `.json` x3, `.exe` x2, `.p7m` x1, `(none)` x1, `.asmdef` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Attribution required; publication boundary: include-with-notices.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.ide.visualstudio; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.ide.visualstudio@2; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.ide.visualstudio-2.0.26/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)