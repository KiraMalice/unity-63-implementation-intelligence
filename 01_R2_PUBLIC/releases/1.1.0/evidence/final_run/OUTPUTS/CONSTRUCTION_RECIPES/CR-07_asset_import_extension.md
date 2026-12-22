# CR-07 Asset importer extension (model/asset postprocessing)

Status: SOURCE_DERIVED_UNTESTED (patterns traced in ai.inference importers and corpus AssetPostprocessor usage:
13 AssetPostprocessor bases in ai.assistant alone).
Target: Unity 6000.3.28f1.

## Pattern (ai.inference-grounded)
1. CustomImporter or AssetPostprocessor subclass in an Editor assembly.
2. CustomEditor for the importer's settings surface (ONNXModelImporterEditor etc. are CustomEditor over importer settings).
3. Domain-load define management when the feature is consent/analytics gated (AnalyticsDefineManager pattern: read
   defines, apply policy, SetScriptingDefineSymbols only on change).
4. Reimport discipline: GUID stability across ForceUpdate verified (EXP-04); importer changes must not rewrite GUIDs.

## Validation approach
- unity command asset commands (asset group, 13 commands) for creation/inspection; console status clean after import.

## Failure cases
- Importers that throw during OnImportAsset leave assets in error state; test with malformed inputs.
- Define mutations trigger recompiles — expect domain reloads and re-register entry points.
