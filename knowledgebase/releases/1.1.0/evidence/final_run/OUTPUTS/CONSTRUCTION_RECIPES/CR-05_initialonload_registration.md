# CR-05 Domain-load registration pattern ([InitializeOnLoad])

Status: TESTED (mechanism) — EXP-03 verified static ctor re-runs across domain loads and SessionState persists
(Editor 6000.3.28f1, 2026-12-22). The registration payload pattern itself is SOURCE_DERIVED from corpus packages.
Target: Unity 6000.3.28f1.

## Pattern (corpus-verified)
1. [InitializeOnLoad] static class with a static constructor (assistant ProtocolInitializer, collab PackageEntryPoint,
   pipeline PipelineServerStartup, rider CallbackInitializer).
2. Do cheap, idempotent registration; capture main-thread context once (collab EditorDispatcher pattern).
3. Persist per-session counters/state in SessionState; per-user state in EditorUserSettings.
4. Guard heavy work: main-process check (pipeline: EditorProcessInfo.IsMainProcess()), define constraints (rider:
   #if TEST_FRAMEWORK), analytics/consent gates (ai.inference AnalyticsDefineManager).
5. On Unity 6.5+ use [NoAutoStaticsCleanup] where the static owner must survive that cleanup (pipeline pattern).

## Failure cases
- Throwing in the static ctor blocks the load path; wrap risky init.
- Assuming statics survive reloads: they are re-created, not preserved (EXP-03).
- Registering twice without idempotency duplicates subscriptions across reloads.
