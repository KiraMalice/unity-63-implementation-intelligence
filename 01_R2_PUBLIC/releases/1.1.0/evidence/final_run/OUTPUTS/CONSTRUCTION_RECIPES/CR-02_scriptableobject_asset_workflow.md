# CR-02 ScriptableObject configuration asset workflow

Status: TESTED — equivalent fixture compiled and executed: EXP-04 ScriptableObject_CreateAsset_Guid_Stable_Across_Reimport
(Editor 6000.3.28f1, test-framework 1.6.0, validation project, 2026-12-22).
Target: Unity 6000.3.28f1.

## Goal
Create a configuration ScriptableObject asset whose references survive reimports.

## Verified pattern (from the executed fixture)
1. var so = ScriptableObject.CreateInstance<T>(); set fields.
2. AssetDatabase.CreateAsset(so, "Assets/Path/Config.asset"); AssetDatabase.SaveAssets().
3. AssetDatabase.AssetPathToGUID(path) yields the stable GUID.
4. AssetDatabase.ImportAsset(path, ImportAssetOptions.ForceUpdate) does NOT change the GUID (verified).
5. Cleanup: AssetDatabase.DeleteAsset(path).

## Ownership/lifecycle
- The asset, not the instance, is the durable object; CreateInstance gives a transient instance until saved.
- For editor-only config that should not be an asset, follow the pipeline UserSettings pattern (CR-08 note).

## Validation
- The exact fixture is preserved at Unity_6_3_Validation_Project/Assets/Experiments/Tests/ImplementationIntelligenceTests.cs.
