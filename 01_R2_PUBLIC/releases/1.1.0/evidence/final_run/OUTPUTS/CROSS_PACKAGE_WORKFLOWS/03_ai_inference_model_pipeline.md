# Cross-package workflow: Model import -> tensor conversion -> encrypted load -> execution boundary

Packages: com.unity.ai.inference 2.6.1 (importers, ModelLoader, Tensor API, samples), com.unity.ai.assistant
(model tooling), engine Unity.InferenceEngine/Sentis native side.

## Flow (source + sample grounded)

1. Import: ONNX/LiteRT/Sentis/Torch model files import through package importers; each has a CustomEditor
   (ONNXModelImporterEditor, LiteRTModelImporterEditor, SentisModelImporterEditor, TorchModelImporterEditor).
   Analytics define SENTIS_ANALYTICS_ENABLED is managed at domain load by AnalyticsDefineManager (traced, EXP dossier).
2. Convert: TextureConverter.ToTensor + TextureTransform (layout/origin/swizzle) with Tensor<float> disposal discipline
   (sample TextureToTensor.cs, read in full).
3. Encrypt/protect: AES-128 stream pattern — IV from stream head, CryptoStream, ModelLoader.Load(Stream)
   (sample LoadEncryptedModel.cs, read in full; editor-side EncryptAndSaveModel.cs produces the asset).
4. Execute: model execution is engine/native side (InferenceEngine); the managed surface schedules and binds tensors.
   Boundary statement: native implementation NOT recovered.

## Live verification status

- Type-load/assembly-level verification only for this package (not installed in validation project — documented
  blocker: requires model assets/services). Samples + source + API index carry the evidence.

## Cross-package note

com.unity.ai.assistant declares Unity.InferenceEngine references in Unity.AI.Search.Editor and ships HFDownloader —
the assistant can fetch/run local models; the two packages meet at the InferenceEngine boundary, not at shared code.
