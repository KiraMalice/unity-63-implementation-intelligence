# PROVENANCE_GAPS — run impl-intel-20261221, Phase 02

Editor: Unity 6000.3.28f1 (8f082d2fe476). Generated 2026-12-21. Denominators: 138 package scope records, 93 unique package IDs, 90 managed-assembly scope rows = 89 unique assembly files.

## What is now verified

- 90/90 managed-assembly scope rows (89 unique files): the exact file exists at the same package-relative path inside the exact-version official Registry distribution with a matching SHA-256 (ASSEMBLY_SOURCE_PROVENANCE.csv, distribution_file_state=distribution_file_present_hash_match).
- 88/90 rows keep baseline EXACT_VERSION_CONFIRMED status: registry tarball downloaded and SHA-256 verified by source-discovery run 20261221-180809, plus distribution file match.
- 14 of 19 downloaded packages mention GitHub URLs in their exact-version package metadata (package.json / README / CHANGELOG / notices). These are recorded as unverified candidates only.

## Gap 1 — upstream Git repository/tag/commit correspondence: NOT established

Zero packages have a verified upstream tag or commit. Candidate URLs found in distribution metadata include both first-party repos (e.g. Unity-Technologies/InputSystem, Unity-Technologies/Unity.Mathematics, Unity-Technologies/nunit, Unity-Technologies/unity-app-ui, Unity-Technologies/com.unity.pipeline) and third-party references bundled in notices (e.g. dotnet/roslyn, jbevain/cecil, nunit/docs). Candidates must not be treated as the package's source repository without tag/commit verification, which this run did not perform.

## Gap 2 — nunit.framework (com.unity.ext.nunit@2.0.5)

Resolved as ONE physical file (sha256 25466626abfea654..., 291,840 bytes, net40\unity-custom\nunit.framework.dll, assembly version 3.5.0.0) present under two PackageCache scope records (com.unity.ext.nunit and com.unity.ext.nunit@d8c07649098d). The exact-version registry distribution contains the same binary (hash match) but no C# source: the package ships a prebuilt DLL. Upstream is the NUnit project; the distribution's notices reference Unity-Technologies/nunit and nunit/docs (unverified). The prior report's duplicate row is a reporting duplication, not two missing assemblies.

## Gap 3 — editor-distributed scopes

120 of 138 scope records are Editor built-in/built-in-like scopes with no independent Registry distribution download. Their provenance is limited to the Editor installation itself (archive-verified); no upstream mapping is possible from public distribution metadata.

## Gap 4 — engine modules

com.unity.modules.* are engine-backed; implementation lives in the Unity Editor binaries, not in independently source-distributed packages. No source correspondence is claimed.

## Gap 5 — asmdef coverage in distributions

Only 1 of 90 assembly rows has a same-named .asmdef inside its distribution (147 asmdefs exist across the 19 downloaded packages, most belonging to source-shipped assemblies whose compiled outputs are not in the managed-assembly catalogue). Most catalogue assemblies are distributed as prebuilt plugin DLLs; mapping to packages is therefore established by path+hash, not by asmdef. Assembly-defining source locations for those DLLs remain unknown where the distribution ships no source.

## Method notes

- correspondence_method / correspondence_confidence fields in ASSEMBLY_SOURCE_PROVENANCE.csv record how each row was verified.
- All paths in outputs are relative to the project root; no user-specific absolute paths.
- PROVENANCE_GRAPH.json keeps typed edges (distributes_via_manifest, scope_of, contains, defines, mentions_unverified). mentions_unverified edges carry the evidence file.
