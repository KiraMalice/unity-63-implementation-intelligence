# Implementation Dossier — com.unity.timeline 1.8.13

- Scope: `com.unity.timeline@1.8.13#cache` (PackageCache/registry)
- Evidence tier: **TIER_A** · Provenance: `INTERNAL_REPOSITORY_NOT_PUBLICLY_ACCESSIBLE`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 34 (computed_estimate, score 0.2500) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.timeline` version `1.8.13`
- Display name: Timeline
- Description: Use Unity Timeline to create cinematic content, game-play sequences, audio sequences, and complex particle effects.
- Unity version field: `6000.0`
- Dependencies declared: `com.unity.modules.director` 1.0.0, `com.unity.modules.animation` 1.0.0, `com.unity.modules.audio` 1.0.0, `com.unity.modules.particlesystem` 1.0.0
- Source availability: 388 files · Samples: 309 in-scope files · Tests: 0 in-scope files · Docs: 262 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 360 · Types detected: 673 · Namespaces: 8

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| DocCodeExamples | GUID:f06555f75b070af458a003d92f9efb00, GUID:02f771204943f4a40949438e873e3eff | Editor / - | UNITY_INCLUDE_TESTS, TIMELINE_INCLUDE_DOC_EXAMPLES |
| Unity.Timeline.Editor | Unity.Timeline | Editor / - | - |
| Unity.Timeline | - | all / - | - |

Unity base-class usage (source-derived): `Editor` x9, `ScriptableObject` x8, `PropertyDrawer` x3, `SettingsProvider` x2, `AssetPostprocessor` x1, `EditorWindow` x1, `MonoBehaviour` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 26:

| Attribute | File | Line |
|---|---|---|
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Activation\ActivationTrackInspector.cs | 6 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Audio\AudioPlayableAssetInspector.cs | 7 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Audio\AudioTrackInspector.cs | 15 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\AnimationPlayableAssetInspector.cs | 8 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\AnimationTrackInspector.cs | 12 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\BasicAssetInspector.cs | 45 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\DirectorNamedColorInspector.cs | 9 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\GroupTrackInspector.cs | 10 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\MarkerInspector.cs | 7 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\TimelineAssetInspector.cs | 8 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\TimelinePreferences.cs | 195 |
| SettingsProvider | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\TimelineProjectSettings.cs | 124 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\TrackAssetInspector.cs | 10 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\inspectors\ClipInspector\ClipInspector.cs | 12 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Playables\ControlPlayableInspector.cs | 9 |
| InitializeOnLoad | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Samples\SampleDependencyImporter.cs | 12 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Signals\SignalAssetInspector.cs | 7 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Signals\SignalAssetInspector.cs | 10 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Signals\SignalEmitterInspector.cs | 10 |
| CustomEditor | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Signals\SignalReceiverInspector.cs | 12 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Window\TimelineWindow.cs | 520 |
| MenuItem | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Window\TimelineWindow.cs | 527 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Runtime\TrackAsset.cs | 92 |
| ContextMenu | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Runtime\Animation\AnimationTrack.cs | 373 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Runtime\Utilities\AnimationPreviewUtilities.cs | 33 |
| RuntimeInitializeOnLoadMethod | UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Runtime\Utilities\AnimatorBindingCache.cs | 35 |

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Signals\SignalAssetInspector.cs)

```csharp
[MenuItem("Assets/Create/Timeline/Signal", false, -124)]
        [UsedImplicitly]
        public static void CreateNewSignal()
        {
            var icon = EditorGUIUtility.IconContent("SignalAsset Icon").image as Texture2D;
            ProjectWindowUtil.StartNameEditingIfProjectWindowExists(ObjectId.InvalidId, CreateInstance<DoCreateSignalAsset>(), "New Signal.signal", icon, null);
        }
```

### Excerpt — MenuItem handler (UNITY_SOURCE_DISCOVERY_WORKING\03_DOWNLOAD_STAGING\REGISTRY\extracted\com.unity.timeline-1.8.13\package\Editor\Window\TimelineWindow.cs)

```csharp
[MenuItem("Assets/Create/Timeline/Timeline", false, -124)]
        public static void CreateNewTimeline()
        {
            var icon = EditorGUIUtility.IconContent("TimelineAsset Icon").image as Texture2D;
            ProjectWindowUtil.StartNameEditingIfProjectWindowExists(ObjectId.InvalidId, CreateInstance<DoCreateTimeline>(), "New Timeline.playable", icon, null);
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 9 files
- IDisposable implementations in 17 files
- Event declarations: 18
- Registration/dispatch call sites: 97
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 30
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 40
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x572, `.cs` x360, `.png` x130, `.md` x4, `.uss` x4, `.asmdef` x3, `(none)` x2, `.json` x2, `.txt` x2, `.p7m` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.timeline; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.timeline@1; UNITY_SOURCE_DISCOVERY_WORKING/03_DOWNLOAD_STAGING/REGISTRY/extracted/com.unity.timeline-1.8.13/package
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)