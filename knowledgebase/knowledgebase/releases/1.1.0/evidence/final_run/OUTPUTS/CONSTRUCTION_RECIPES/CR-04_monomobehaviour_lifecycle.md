# CR-04 MonoBehaviour lifecycle correctness

Status: TESTED — lifecycle order verified live: EXP-02 (Editor 6000.3.28f1, play mode, console-captured, 2026-12-22).
Target: Unity 6000.3.28f1.

## Verified order (play mode)
Awake (frame 0) -> OnEnable (frame 0) -> Start (frame 1) -> Update (frames 1..n) -> OnDisable (exit) -> OnDestroy (exit).
Time.frameCount resets on play-mode entry/exit; OnDisable/OnDestroy see frame 0.

## Construction rules derived from corpus packages
- Register events/subscriptions in OnEnable, unsubscribe in OnDisable (pairs observed across corpus; e.g. registration
  call sites catalogued in LIFECYCLE_AND_OWNERSHIP_MAP.jsonl).
- Dispose native-backed objects (tensors, handles) with using/Dispose; ai.inference samples show the discipline.
- For Editor-side components, prefer [ExecuteAlways] only when the component must act outside play mode.

## Validation
- Fixture preserved: Unity_6_3_Validation_Project/Assets/Experiments/LifecycleProbe.cs.
