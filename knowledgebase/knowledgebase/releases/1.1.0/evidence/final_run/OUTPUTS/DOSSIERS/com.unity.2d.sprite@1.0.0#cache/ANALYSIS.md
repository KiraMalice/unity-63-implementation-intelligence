# Implementation Dossier — com.unity.2d.sprite 1.0.0

- Scope: `com.unity.2d.sprite@1.0.0#cache` (PackageCache/builtin)
- Evidence tier: **TIER_C** · Provenance: `EDITOR_DISTRIBUTED_SOURCE_VERIFIED`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 22 (computed_estimate, score 0.3000) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.2d.sprite` version `1.0.0`
- Display name: 2D Sprite
- Description: Use Unity Sprite Editor Window to create and edit Sprite asset properties like pivot, borders and Physics shape
- Unity version field: `2019.2`
- Dependencies declared: none
- Source availability: 54 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 7 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 54 · Types detected: 141 · Namespaces: 9

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| Unity.2D.Sprite.Editor | GUID:343deaaf83e0cee4ca978e7df0b80d21, GUID:2bafac87e7f4b9b418d9448d219b01ab | Editor / - | - |
| Unity.2D.Sprite.Package.EditorTests | Unity.2D.Sprite.Editor | Editor / - | - |

Unity base-class usage (source-derived): `ScriptableObject` x4, `AssetPostprocessor` x3, `EditorWindow` x3, `SettingsProvider` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 24:

| Attribute | File | Line |
|---|---|---|
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 49 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 55 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 61 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 67 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 73 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 79 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 85 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 91 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 116 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 133 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 139 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 145 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 151 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 157 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 163 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 169 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 175 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 187 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 201 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs | 213 |
| InitializeOnLoad | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\SpriteEditor\SpriteEditorWindow.cs | 219 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\SpriteEditor\SpriteEditorWindow.cs | 1647 |
| SettingsProvider | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\SpriteEditor\SpriteEditorWindowSettings.cs | 20 |
| SerializeReference | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\SpriteEditorModule\SpriteOutlineModule.cs | 221 |

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\ObjectMenuCreation\MenuItems.cs)

```csharp
[MenuItem("Assets/Create/2D/Sprites/Triangle", priority = (int)SpriteAssetMenuPriority.Triangle)]
        static void AssetsCreateSpritesTriangle(MenuCommand menuCommand)
        {
            ItemCreationUtility.CreateAssetObjectFromTemplate<Texture2D>("Packages/com.unity.2d.sprite/Editor/ObjectMenuCreation/DefaultAssets/Textures/v2/Triangle.png");
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.2d.sprite@5b922524bd83\Editor\SpriteEditor\SpriteEditorWindow.cs)

```csharp
[MenuItem("Window/2D/Sprite Editor", priority = 0)]
        static private void OpenSpriteEditorWindow()
        {
            SpriteEditorWindow.GetWindow(Selection.activeObject);
        }
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 1 files
- IDisposable implementations in 0 files
- Event declarations: 17
- Registration/dispatch call sites: 96
- Coroutine call sites: 0 · async/await sites: 0
- try/catch sites: 11
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 45
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 1
- File types in scope: `.meta` x126, `.cs` x54, `.png` x35, `.uss` x5, `.uxml` x5, `.md` x3, `.asmdef` x2, `.json` x1, `.overlay` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.2d.sprite; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.2d.sprite@5b922524bd83
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)