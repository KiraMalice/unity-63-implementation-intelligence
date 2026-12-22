# PACKAGE_IMPLEMENTATION_PATTERNS — run impl-intel-20261221

Generated 2026-12-21T14:28:06Z. Evidence basis: exact-version Registry distributions (hash-verified) and assembly metadata. Lexical observations only; no behaviour beyond occurrence is asserted.

## Pattern occurrence by package (from Phase 04 scan)

| package | version | InitializeOnLoad | RuntimeInit | ScriptableObject | Provider classes | Registry classes | UnityEvent | async/await |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| com.unity.ai.assistant | 2.23.0-pre.2 | 94 | 3 | 10 | 40 | 16 | 0 | 2990 |
| com.unity.collab-proxy | 2.14.0 | 7 | 0 | 1 | 9 | 1 | 0 | 268 |
| com.unity.pipeline | 1.2.0 | 34 | 4 | 5 | 2 | 5 | 0 | 348 |
| com.unity.burst | 1.8.31 | 1 | 7 | 2 | 8 | 0 | 0 | 0 |
| com.unity.ai.inference | 2.6.1 | 1 | 7 | 3 | 3 | 0 | 0 | 44 |
| com.unity.dt.app-ui | 2.2.4 | 3 | 4 | 26 | 4 | 1 | 0 | 171 |
| com.unity.visualscripting | 1.9.12 | 1 | 26 | 5 | 31 | 0 | 13 | 2 |
| com.unity.ide.rider | 3.1.0 | 2 | 0 | 1 | 3 | 0 | 0 | 0 |
| com.unity.collections | 2.7.1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| com.unity.nuget.mono-cecil | 1.11.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| com.unity.nuget.newtonsoft-json | 3.2.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| com.unity.ext.nunit | 2.0.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Sample/test asmdef structure

- Sample and test assembly definitions with platform/include/define constraints are indexed in SAMPLE_TO_API_MAP.jsonl (42 asmdefs).
- Test attributes observed (static counts, not execution): 2984 across 435 test source files in 10 packages.
- Sample files: 1276 in 6 packages.

## Limitations

- Pattern counts are lexical; ordering guarantees, threading affinity and lifecycle semantics are not asserted.
- Tests were inspected, never executed. No test-pass claims are made.
- Redistribution restrictions apply to most source; this document contains only counts, paths and metadata.
