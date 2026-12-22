# Implementation Dossier — com.unity.ugui 2.0.0

- Scope: `com.unity.ugui@2.0.0#cache` (PackageCache/builtin)
- Evidence tier: **TIER_C** · Provenance: `EDITOR_DISTRIBUTED_SOURCE_VERIFIED`
- Rights: `Restricted` · Publication: `metadata-and-link-only`
- Priority: 24 (computed_estimate, score 0.3000) · Expected depth: deep
- Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:16:18Z


## 2.1 Identity and responsibility boundaries

- Name: `com.unity.ugui` version `2.0.0`
- Display name: uGUI
- Description: uGUI (Unity UI) is a set of tools for developing user interfaces for games and applications. It is a GameObject-based UI system that uses Components and the Game View to arrange, position, and style user interfaces. ​ You cannot use Unity UI to create or change user interfaces in the Unity Editor.
- Unity version field: `2019.2`
- Dependencies declared: `com.unity.modules.ui` 1.0.0, `com.unity.modules.imgui` 1.0.0
- Source availability: 357 files · Samples: 0 in-scope files · Tests: 0 in-scope files · Docs: 474 docs; 0 xml-doc files


## 2.2 Assembly and code architecture

- C# files scanned: 357 · Types detected: 624 · Namespaces: 21

| Assembly | References | Platforms (in/excl) | Define constraints |
|---|---|---|---|
| UnityEditor.UI.Analytics | UnityEngine.UI, Unity.TextMeshPro | Editor / - | - |
| Unity.TextMeshPro.Editor | Unity.TextMeshPro, Unity.RenderPipelines.HighDefinition.Editor, Unity.RenderPipelines.Core.Runtime, Unity.RenderPipelines.HighDefinition.Runtime | Editor / - | - |
| UnityEditor.UI | UnityEngine.UI | Editor / - | - |
| Unity.InternalAPIEngineBridge.004 | - | all / - | - |
| Unity.TextMeshPro | GUID:43b111c4a445f446abd2c02e77750ff5 | all / - | - |
| UnityEngine.UI | UnityEngine.UIElementsModule | all / - | - |
| UnityEditor.UI.Common.Tests | Unity.TextMeshPro, Unity.TextMeshPro.Editor, UnityEditor.UI, UnityEngine.UI, UnityEngine.TestRunner, UnityEditor.TestRunner | Editor / - | UNITY_INCLUDE_TESTS |
| Unity.TextMeshPro.Editor.Tests | Unity.TextMeshPro, Unity.TextMeshPro.Editor | Editor / - | UNITY_INCLUDE_TESTS |
| UnityEditor.UI.EditorTests | UnityEditor.UI, UnityEngine.UI | Editor / - | - |
| Unity.TextMeshPro.Tests | Unity.TextMeshPro | all / - | UNITY_INCLUDE_TESTS |
| UnityEngine.UI.Tests | UnityEngine.UI, UnityEngine.TestRunner, UnityEditor.TestRunner | all / - | UNITY_INCLUDE_TESTS |

Unity base-class usage (source-derived): `MonoBehaviour` x147, `Editor` x25, `PropertyDrawer` x22, `EditorWindow` x8, `ScriptableObject` x6, `AssetPostprocessor` x1, `SettingsProvider` x1



## 2.3 Entry points and execution flows

Detected entry points (attribute hooks), first 40 of 122:

| Attribute | File | Line |
|---|---|---|
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 22 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 30 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 43 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 106 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 126 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 135 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 175 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 181 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 257 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 268 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 277 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 313 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 346 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 357 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 374 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 380 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 402 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 408 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 424 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 452 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 458 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs | 479 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_CreateObjectMenu.cs | 21 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_CreateObjectMenu.cs | 80 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_CreateObjectMenu.cs | 120 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_CreateObjectMenu.cs | 133 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_CreateObjectMenu.cs | 141 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_FontAssetCreatorWindow.cs | 18 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_TextContainerEditor.cs | 8 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_ColorGradientAssetMenu.cs | 10 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_ColorGradientEditor.cs | 8 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_DropdownEditor.cs | 8 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_EditorPanel.cs | 8 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_EditorPanelUI.cs | 8 |
| InitializeOnLoadMethod | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_EditorResourceManager.cs | 12 |
| CustomEditor | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_FontAssetEditor.cs | 45 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_FontAsset_CreationMenu.cs | 15 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_FontAsset_CreationMenu.cs | 59 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_FontAsset_CreationMenu.cs | 60 |
| MenuItem | Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_FontAsset_CreationMenu.cs | 66 |

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_ContextMenus.cs)

```csharp
[MenuItem("CONTEXT/Texture/Copy", false, 2000)]
        static void CopyTexture(MenuCommand command)
        {
            m_copiedTexture = command.context as Texture;
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_CreateObjectMenu.cs)

```csharp
[MenuItem("GameObject/3D Object/Text - TextMeshPro", false, 30)]
        static void CreateTextMeshProObjectPerform(MenuCommand command)
        {
            GameObject go = ObjectFactory.CreateGameObject("Text (TMP)");

            // Add support for new prefab mode
            StageUtility.PlaceGameObjectInCurrentStage(go);

            TextMeshPro textComponent = ObjectFactory.AddComponent<TextMeshPro>(go);

            if (textComponent.m_isWaitingOnResourceLoad == false)
            {
                // Get reference to potential Presets for <TextMeshPro> component
                Preset[] presets = Preset.GetDefaultPresetsForObject(textComponent);

                if (presets == null || presets.Length == 0)
                {
                    textComponent.text = "Sample text";
                    textComponent.alignment = TextAlignmentOptions.TopLeft;
                }
                else
                {
                    textComponent.renderer.sortingLayerID = textComponent._SortingLayerID;
                    textComponent.renderer.sortingOrder = textComponent._SortingOrder;
                }

                if (TMP_Settings.autoSizeTextContainer)
                {
                    Vector2 size = textComponent.GetPreferredValues(TMP_Math.FLOAT_MAX, TMP_Math.FLOAT_MAX);
                    textComponent.rectTransform.sizeDelta = size;
// ... truncated ...
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMPro_FontAssetCreatorWindow.cs)

```csharp
[MenuItem("Window/TextMeshPro/Font Asset Creator", false, 2025)]
        public static void ShowFontAtlasCreatorWindow()
        {
            var window = GetWindow<TMPro_FontAssetCreatorWindow>();
            window.titleContent = new GUIContent("Font Asset Creator");
            window.Focus();

            // Make sure TMP Essential Resources have been imported.
            window.CheckEssentialResources();
        }
```

### Excerpt — MenuItem handler (Unity_6_3_Source_Archive\verbatim-originals\package_cache\com.unity.ugui@44a561608371\Editor\TMP\TMP_ColorGradientAssetMenu.cs)

```csharp
[MenuItem("Assets/Create/TextMeshPro/Color Gradient", false, 220)]
        internal static void CreateColorGradient(MenuCommand context)
        {
            string filePath;

            if (Selection.assetGUIDs.Length == 0)
                filePath = "Assets/New TMP Color Gradient.asset";
            else
                filePath = AssetDatabase.GUIDToAssetPath(Selection.assetGUIDs[0]);

            if (Directory.Exists(filePath))
            {
                filePath += "/New TMP Color Gradient.asset";
            }
            else
            {
                filePath = Path.GetDirectoryName(filePath) + "/New TMP Color Gradient.asset";
            }

            filePath = AssetDatabase.GenerateUniqueAssetPath(filePath);

            // Create new Color Gradient Asset.
            TMP_ColorGradient colorGradient = ScriptableObject.CreateInstance<TMP_ColorGradient>();

            // Create Asset
            AssetDatabase.CreateAsset(colorGradient, filePath);

            //EditorUtility.SetDirty(colorGradient);

            AssetDatabase.SaveAssets();
// ... truncated ...
```

Evidence label for all detected hooks: DIRECTLY_OBSERVED (exact-version source scan). Full trigger-to-completion traces: see WORKFLOW_CATALOGUE.csv and deepened traces where present.


## 2.4/2.5 State, ownership, concurrency (source-derived signals)

- Static singleton-style fields detected in 11 files
- IDisposable implementations in 3 files
- Event declarations: 16
- Registration/dispatch call sites: 230
- Coroutine call sites: 16 · async/await sites: 2
- try/catch sites: 15
Ownership and lifetime conclusions require the lifecycle map (LIFECYCLE_AND_OWNERSHIP_MAP.jsonl); no lifetime claim is made from field names alone.


## 2.6 Serialization, assets and persistence

- AssetDatabase call sites: 277
- CreateAssetMenu hooks: 0
- SerializeReference hooks: 0
- File types in scope: `.meta` x483, `.cs` x357, `.psd` x31, `.asmdef` x11, `.md` x3, `.json` x3, `.cginc` x2, `.unitypackage` x2, `.shader` x1


## Limitations and evidence status

- All source-derived facts above are labeled DIRECTLY_OBSERVED via deterministic text scan of the exact captured version; scans are lexical, not AST-level, and type/base detections may include false positives/negatives in generated or heavily macro'd code.
- Behavioral claims requiring runtime proof are deferred to Phase 3 live experiments or Phase 4 test execution.
- Native/engine internals: UNKNOWN (not recovered).
- Rights: Restricted; publication boundary: metadata-and-link-only.


Source paths (relative): Unity_6_3_Source_Archive/PROJECTS/PackageExtractionProject_Universal3D_6000.3.28f1/PACKAGES/com.unity.ugui; Unity_6_3_Source_Archive/verbatim-originals/package_cache/com.unity.ugui@44a561608371
Evidence file: SOURCE_SCAN_EVIDENCE.jsonl (same directory)