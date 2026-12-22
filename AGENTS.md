# Agent Instructions — Unity 6.3 Implementation Intelligence

Scope is Unity Editor 6000.3.28f1. Current release: 1.1.0. The repository is private; if access fails, report authorization failure rather than claiming files are absent.

## Read first
1. This file.
2. llms.txt.
3. 01_R2_PUBLIC/releases/1.1.0/LLM_ENTRY_POINT.md.
4. docs/LLM_USAGE.md.
5. 01_R2_PUBLIC/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md.

Do not load the complete manifest or master index into context. Start with catalog/packages/index.json, open the relevant package catalogue, then retrieve only the necessary dossier, API partition, recipe, workflow, experiment, validation, or rights record. Read underlying evidence before making claims; catalogue rows and filenames are locators, not proof.

## Evidence routing
- Package behaviour: OUTPUTS/DOSSIERS/<scope>/ANALYSIS.md; DEEPENING.md if present.
- Exact API: baseline/API_INDEX/PACKAGE_PARTITIONS or ASSEMBLY_PARTITIONS.
- Editor implementation: OUTPUTS/CONSTRUCTION_RECIPES/.
- Cross-package design: OUTPUTS/CROSS_PACKAGE_WORKFLOWS/.
- Observed runtime/editor behaviour: OUTPUTS/LIVE_EDITOR_EXPERIMENTS/ and SAMPLES_AND_TESTS_DEEP_REVIEW/.
- Claim traceability: OUTPUTS/BEHAVIOUR_EVIDENCE_INDEX.jsonl and dossier SOURCE_SCAN_EVIDENCE.jsonl.
- Gaps: OUTPUTS/UNKNOWN_AND_GAPS_REGISTER.csv.
- Rights: baseline/LICENSING_AND_PUBLICATION/ and OUTPUTS/LICENSING_AND_PROVENANCE/.

Preserve evidence labels exactly: DIRECTLY_OBSERVED, VERIFIED_BY_TEST, OFFICIALLY_DOCUMENTED, STRONGLY_INFERRED, HYPOTHESIS, UNKNOWN, NOT_APPLICABLE. API metadata is not complete implementation source. A test fixture does not prove a test ran. An experiment applies only to its recorded setup.

## GitHub paths
Manifest paths are relative to the R2 release root. Usually prepend 01_R2_PUBLIC/. For names containing #, the manifest path may use an underscore-normalized key. If that path is absent, use the manifest's source_path prefixed with 01_R2_PUBLIC/releases/1.1.0/evidence/. Keep the literal # in the repository path.

## Integrity and rights
The GitHub copy is a reading mirror, not a verified byte-identical replica. Audit results found 193 path aliases and 260 file-size differences against the R2 manifest. Some differences may be line-ending normalization; every GitHub blob has not been hash-checked. Never claim the mirror passes upstream SHA-256. For exact integrity, download using the R2 manifest and run tools/verify_bundle.py.

Public access is not a licence grant. Preserve rights_classification and rights_note. The 1.1.0 operator publication did not reclassify restricted/unclear records or close the legal review queue. Do not redistribute beyond the recorded publication boundary.

Always answer for Unity 6000.3.28f1 unless comparison is requested. Cite repository path and useful line/record pointers. State when evidence is missing or metadata-only.