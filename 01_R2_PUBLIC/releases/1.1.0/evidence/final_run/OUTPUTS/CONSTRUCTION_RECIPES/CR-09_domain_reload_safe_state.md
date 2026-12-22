# CR-09 Domain-reload-safe state and cleanup

Status: TESTED (mechanism) — EXP-03 (SessionState persistence + static ctor re-run across reloads, 2026-12-22).
Target: Unity 6000.3.28f1.

## Rules
1. Per-session state: SessionState (GetInt/SetInt/GetString...). Survives domain reloads, dies with the Editor session.
2. Per-user state: EditorUserSettings (persists across sessions; machine/user scoped).
3. Per-project state: project assets or UserSettings files (pipeline EditorPipelineConfig pattern: UserSettings/, not
   an asset).
4. Statics: re-created every domain load; treat as cache, not storage (pipeline CodeLoadCount pattern increments a
   SessionState-backed counter each load).
5. Cleanup: OnDestroy/OnDisable for scene objects; for Editor windows, OnDisable/OnDestroy plus explicit unregistration
   where the API offers it; corpus entry points show re-create-over-teardown as the dominant Editor pattern.

## Validation
- EXP-03 fixture: DomainReloadProbe.cs (SessionState counter incremented per load; observed count 2 across reloads).
