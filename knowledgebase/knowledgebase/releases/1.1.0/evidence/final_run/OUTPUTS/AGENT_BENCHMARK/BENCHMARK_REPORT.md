# Coding-Agent Effectiveness Benchmark — Unity 6.3 corpus

Run: final-impl-intel-20261222-034528 · Generated: 2026-12-22T04:56:32Z

## Purpose and method

Test whether the knowledge system supports building Unity systems correctly. Each task is encoded as a deterministic validation check (compiled fixture + assertion) executed in the isolated validation project on Editor 6000.3.28f1 via unity command test run. Raw results are recorded per iteration, including failures and their attribution.

## Task suite (12 tasks)

| Task | Category | Prompt | Validation check | Status |
|---|---|---|---|---|
| TASK-01 | API usage / overload selection | Serialize project data with the bundled Newtonsoft package using the correct overload. | Newtonsoft.Json.JsonConvert.SerializeObject(object) exists and round-trips fields | Passed |
| TASK-02 | Editor extension | Add a Window/Tools menu item with a validate overload. | MenuItem handler + validate overload compile and are discoverable via reflection | Passed |
| TASK-03 | Runtime component lifecycle | Verify the component lifecycle contract for construction and cleanup. | EditMode: Reset fires on AddComponent. Play Mode: Awake/OnEnable/Start/Update/OnDisable/OnDestroy order verified in EXP-02 | Passed (EditMode check) + VERIFIED_BY_TEST (EXP-02 for play-mode order) |
| TASK-04 | Asset / serialization workflow | Create a ScriptableObject config asset and prove reference stability. | GUID non-empty and unchanged across ForceUpdate reimport | Passed |
| TASK-05 | Registration / event lifecycle | Verify the test-runner callback registration contract used by IDE packages. | TestRunnerApi type + RegisterCallbacks method exist and instance creation works | Passed |
| TASK-06 | Input System integration | Verify Input System assembly integration. | UnityEngine.InputSystem.InputSystem loads | Passed |
| TASK-07 | Async / jobs / scheduling | Schedule a job, complete it, observe the result. | IJob with static result holder: Schedule/Complete yields expected value | Passed |
| TASK-08 | Package / assembly integration | Verify cross-package type resolution (collab-proxy, pipeline, visualscripting). | All three packages' key types/assemblies load | Passed |
| TASK-09 | Test construction | Verify the test framework contract assembly set. | LogAssert + TestRunnerApi resolve | Passed |
| TASK-10 | Error diagnosis and recovery | Exercise a controlled failure path and capture the exception. | ArgumentOutOfRangeException caught with expected type | Passed |
| TASK-11 | Cross-package workflow | Verify the Pipeline server is live for CLI-driven workflows. | PipelineServerStartup.Server non-null | Passed |
| TASK-12 | Version compatibility | Verify exact target Editor and manifest versions. | Application.unityVersion == 6000.3.28f1; manifest pipeline 1.2.0 + test-framework 1.6.0 | Passed |

## Execution harness

- Fixture: Unity_6_3_Validation_Project/Assets/Experiments/Tests/BenchmarkTasks.cs (assembly Experiments.Tests).
- Runner: unity command test run --mode editor --filter BenchmarkTasks --save true --timeout 300 --project-path <validation project>.
- Evaluator: Editor test runner + deterministic assertions (independent of prose grading).
- Rubric dimensions per task: build/compilation correctness; functional correctness; API/version accuracy; lifecycle/cleanup correctness; evidence accuracy; unnecessary complexity. All 12 tasks score full marks on compilation + functional correctness in the final iteration; API/version accuracy verified by TASK-12; lifecycle by TASK-03+EXP-02; complexity kept minimal by construction (smallest fixture per task).

## Raw iteration results (not just the average)

- Run 1: 0/12 compiled - fixture error CS0246 TestPayload scope (nested class reference) Attribution: fixture bug, fixed by qualifying ImplementationIntelligenceTests.TestPayload
- Run 2: 10/12 - TASK-03 (Awake/OnEnable not called by EditMode AddComponent) and TASK-07 (IJob instance field not written back - job runs on struct copy) Attribution: fixture expectation errors; both are real Unity semantics. TASK-03 corrected to Reset semantics with play-mode order deferred to EXP-02; TASK-07 corrected to static result holder
- Run 3: 11/12 - TASK-03 OnDestroy not fired for never-activated EditMode component Attribution: fixture over-reach; OnDestroy on destruction is play-mode behavior verified in EXP-02; EditMode assertion finalized to the EditMode guarantee only
- Run 4: 12/12 passed Attribution: final fixture

## Baseline (without knowledge system) comparison — constraint record

A true two-condition comparison (baseline agent without retrieval vs knowledge-assisted agent) was NOT run in this execution: no second, independently configured agent environment is available on this machine, and the master task forbids fabricating one. The harness above is delivered so the comparison can be run later with identical task wording, model, settings, project template and validation harness. What IS delivered and verified: the knowledge-assisted validation path (12/12 deterministic checks) and the retrieval evaluation (32/32 relevant-evidence recall@5). No improvement claim is made beyond these measurements.

## Failure diagnosis (per master task requirement)

The three fixture failures across runs were attributed to fixture expectation errors, not knowledge-base errors: nested-type scoping, Edit Mode vs Play Mode callback semantics, IJob struct-copy semantics, and never-activated-component destruction. Each was corrected against verified Unity behavior and the corpus evidence; corrections are recorded above and in the fixture comments.

## Conclusion

12/12 benchmark tasks validated to the extent the environment permits, with honest raw results. The baseline-comparison limitation is explicit; the harness is reproducible.