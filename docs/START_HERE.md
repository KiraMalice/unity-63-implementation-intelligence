# START HERE

This repository distributes the Unity 6.3 Implementation Intelligence corpus for Unity Editor **6000.3.28f1**. Current release: **1.1.0**.

## For an LLM

Read AGENTS.md, llms.txt, docs/LLM_USAGE.md, 01_R2_PUBLIC/releases/1.1.0/LLM_ENTRY_POINT.md, and 01_R2_PUBLIC/releases/1.1.0/evidence/final_run/OUTPUTS/RETRIEVAL_SYSTEM/AGENT_ENTRY_POINT.md. Then route through catalog/packages/index.json, open one package catalogue, and retrieve only the relevant evidence files.

The corpus is already checked in under 01_R2_PUBLIC/releases/1.1.0/. A separate download is not needed for ordinary reading.

## For a local coding agent

    git clone https://github.com/KiraMalice/unity-63-implementation-intelligence.git
    cd unity-63-implementation-intelligence
    python tools/search_knowledgebase.py --query "your Unity topic"

Add --include-api for exact API metadata, or --package com.unity.inputsystem to narrow by package.

## Exact download and verification

The GitHub mirror is convenient for reading but is not byte-identical to every upstream R2 object. For SHA-256 verification, download and verify the upstream release:

    python tools/download_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence
    python tools/verify_bundle.py --manifest https://pub-40db5db20a7848a4a92eb3b886be1349.r2.dev/releases/1.1.0/manifest.json --dest evidence

## Scope and exclusions

The release contains 1,065 evidence files and 92 package catalogues: dossiers, API metadata, provenance, implementation references, recipes, workflows, experiments, validation, and rights records. The verbatim Unity source archive (~3.95 GiB), working Unity projects, source-discovery tree, and Assembly Intelligence binaries are not included. API metadata is not full implementation source.

The repository is private; connected agents need permission. Public R2 access does not grant a licence. Read docs/RIGHTS_AND_PROVENANCE.md before reuse or redistribution.