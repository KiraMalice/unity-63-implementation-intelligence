# Publication Boundaries — Unity 6.3 Final Implementation Intelligence

Run: final-impl-intel-20261222-034528 · Phase 11 · Generated 2026-12-22

## The central distinction

This deliverable is complete as a **local, controlled knowledge system**. Public redistribution of any material derived from Unity package source or binaries **remains gated** by the outstanding human legal review. The two states must not be conflated:

- **Local/controlled (this machine, this project):** full analysis, dossiers, evidence ledgers, decompilation findings, diagrams, recipes, benchmarks. Permitted use: private study, agent assistance on this machine, internal documentation.
- **Public/notion (outside this boundary):** only content already determined to be permitted — original explanations written from scratch, safe metadata (package IDs, versions, assembly names, type names), permitted links, and non-infringing summaries. Everything else is HOLD_FOR_HUMAN_REVIEW.

## Provenance and rights distinctions kept intact

The accepted v2 provenance and rights decisions (RIGHTS_REVALIDATION_FINAL.csv, 138 scope records) remain authoritative. No new independently validated evidence superseding them was found in Phases 0–10. The following distinctions are preserved exactly:

1. Exact Registry distribution verification — byte-verified tarball contents.
2. Manifest-declared repository/revision — what package.json declares; not proof of identity.
3. Independently verified upstream tag/commit — fetched and hash-compared upstream.
4. Public mirror tag/import commit — a mirror tag is **not** an original Unity upstream commit.
5. Internal/private repository — not publicly verifiable.
6. Editor-distributed source — source shipped inside the Editor install.
7. Engine-backed boundary — implementation lives in the closed engine; no standalone source claimed.
8. Unknown origin — honestly recorded as unknown.

Standing rules applied throughout: a matching version string is not byte-identity proof; public availability is not a licence grant; a declared revision is not an independently verified upstream commit.

## The 18 human-owned legal review items

LEGAL_REVIEW_QUEUE.csv carries LRQ-001 through LRQ-018, all owned by **human legal**, all status OPEN:

- 16 restricted-public-availability publication-boundary items (packages with public mirrors/repos where redistribution stays Restricted regardless of visibility).
- 2 attribution-obligation verification items (com.unity.ide.rider, com.unity.ide.visualstudio).
- 1 upstream NUnit licence-relation item (com.unity.ext.nunit prebuilt assembly wrapper origin).
- 1 UnityCsReference reference-only restriction item (LRQ-018): engine implementation analysis used UnityCsReference as reference material only; no engine implementation source is claimed recovered; derivative documentation must respect the reference-only constraint.

These items stay open until a qualified human resolves them. This project does not guess legal conclusions, broaden rights, or publish restricted materials. The queue does not block technical work: all technical deliverables proceeded.

## Rights classification summary (from RIGHTS_STATUS_SUMMARY.csv)

- Restricted: 43 scope records — metadata-and-link-only publication permitted.
- Unclear: 93 scope records — hold-for-review for anything beyond metadata; analysis stays local.
- Attribution required: 2 scope records — include-with-notices only after human confirmation of exact attribution text.

Classifications are workflow controls, not legal opinions.

## HOLD_FOR_HUMAN_REVIEW marking

All materials affected by Restricted/Unclear classifications or the legal queue are marked HOLD_FOR_HUMAN_REVIEW for any publication destination outside this machine. Only the following are publishable anywhere: original explanations, safe metadata, permitted links, non-infringing summaries. Notion publication (Phase 13) follows exactly this rule: indexes, statuses, counts, and original summaries only — no package source, no decompiled output, no proprietary binaries, no oversized canonical indexes.

## UnityCsReference constraint

UnityCsReference remains reference-only. It is not treated as recovered engine implementation anywhere in this deliverable, and engine-backed dossiers describe boundaries, not recovered engine source.
