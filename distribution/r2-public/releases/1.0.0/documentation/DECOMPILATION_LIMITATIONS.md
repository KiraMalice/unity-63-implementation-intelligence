# DECOMPILATION_LIMITATIONS

- Zero assemblies were decompiled. Every one of the 90 baseline managed-assembly scope rows carries an explicit
  eligibility decision in DECOMPILATION_ELIGIBILITY.csv: 64 PROHIBITED_OR_RESTRICTED, 25 UNRESOLVED,
  1 PERMITTED_LOCAL_ANALYSIS_ONLY (held for human review, not auto-expanded).
- The single PERMITTED_LOCAL_ANALYSIS_ONLY row does not establish permission to decompile, and separately does not
  establish permission to place reconstructed material into an AI-facing knowledgebase (Phase 2B.0 gate;
  Unity Terms of Service sections 17.3.1, 17.2(dd), 17.2(ee), 17.2(ff), 26 as reviewed 2026-12-22).
- No decompiler was installed or invoked. No system configuration changed.
- Consequence: implementation knowledge for precompiled scopes comes from exact-version source where available,
  otherwise from API metadata, XML documentation, samples, tests, and live Editor experiments only.
- The 18 outstanding human legal-review items remain open and human-owned; a qualified human resolving one of them
  would produce a versioned rights delta before any eligibility change.
