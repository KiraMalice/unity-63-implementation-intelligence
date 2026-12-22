# Samples and Tests Deep Review — Unity 6.3 corpus

Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:46:06Z

## Scope and method

- Baseline discovery (1,276 sample files, 435 test source files, 2,984 test attributes, 1,667 fixture/test assets) revalidated from the accepted catalogues.
- This pass: representative sample source read in full; test-contract map generated for every test fixture group; six package contracts executed live in the isolated validation project (EXP-04).
- Distinction kept throughout: test discovery != test inspection != test execution != verified pass.

## Sample distribution (non-.meta files)

- com.unity.inputsystem: 188 sample files
- com.unity.timeline: 132 sample files
- com.unity.ai.navigation: 97 sample files
- com.unity.dt.app-ui: 97 sample files
- com.unity.ai.inference: 49 sample files
- com.unity.searcher: 15 sample files

## Representative sample reviews (read in full)

### com.unity.ai.inference 2.6.1 — Samples~/Convert textures to tensors/TextureToTensor.cs

- Lesson: texture-to-tensor conversion API surface. Tensor<float> with TensorShape(NCHW default or NHWC via TextureTransform.SetTensorLayout), channel truncation by shape, linear resampling by target size, CoordOrigin.BottomLeft, ChannelSwizzle presets and explicit channel mapping, chainable TextureTransform.
- Disposal contract visible: every Tensor is used in a using block — tensors own native buffers and MUST be disposed (DIRECTLY_OBSERVED from sample source; consistent with the package's IDisposable-heavy design).
- API usage links: Unity.InferenceEngine.Tensor<T>, TensorShape, TextureConverter.ToTensor, TextureTransform, TensorLayout, CoordOrigin, ChannelSwizzle — resolvable in the API index (4,677 members).

### com.unity.ai.inference 2.6.1 — Samples~/Encrypt a model/LoadEncryptedModel.cs

- Lesson: encrypted model loading. AES-128 key bytes + IV read from the encrypted stream head; CryptoStream over MemoryStream; ModelLoader.Load(Stream) accepts the decrypting stream directly.
- Editor counterpart (Editor/EncryptAndSaveModel.cs) uses the 'Sentis > Sample Model Encryption' window to produce the .bytes asset — sample pair documents a complete encrypt/decrypt workflow.
- Note: sample hardcodes a 16-byte key for illustration; the review records this as illustrative, not best practice (per master task: do not assume a shipped sample is best practice).

### Sample groups not individually read (proportionate coverage)

- com.unity.dt.app-ui (45), com.unity.inputsystem (45), com.unity.timeline (29), com.unity.ai.navigation (20), com.unity.searcher (4): catalogued; inputsystem/timeline/app-ui contracts smoke-verified at assembly/type level in EXP-04. Full per-sample review is proportionate-depth work queued in the gaps register where evidence did not require it.

## Test execution status (truthful labels)

- Executed and passed: 6 EXP-04 contract tests (see TEST_CONTRACT_MAP.csv executed rows), Editor 6000.3.28f1, test-framework 1.6.0, validation project.
- Inspected only: all baseline-catalogued fixture groups (status 'inspected (static catalogue)').
- Not run: package test suites inside their own distributions (require package-specific fixtures/services); recorded per fixture group, not converted to passes.
- Run 1 of EXP-04 had 2 fixture-expectation failures (wrong namespace/assembly-name assumptions), corrected against corpus source and rerun to 6/6; both runs preserved in LIVE_EDITOR_EXPERIMENTS.

## Contracts map

See TEST_CONTRACT_MAP.csv (25 rows): package -> workflow/API -> fixture/test -> assertions -> observed status -> evidence.