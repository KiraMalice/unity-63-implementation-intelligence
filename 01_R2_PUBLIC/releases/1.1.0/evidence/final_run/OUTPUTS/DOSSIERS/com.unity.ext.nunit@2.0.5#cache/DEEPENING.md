# Deepened analysis — com.unity.ext.nunit 2.0.5 (priority 12)

Contract-level deepening (binary distribution; 0 .cs files, 2 assemblies, 916 types, 6,712 API members; two scope
records kept separate per baseline rule: PackageCache and BuiltInPackages).

- Role in corpus: the NUnit framework the Unity Test Framework executes against. Every test package in the corpus
  (test-framework 1.x, collections tests, ai.inference tests) compiles against this assembly set.
- Public surface: NUnit.Framework (Assert, TestCase, [Test], [SetUp]/[TearDown], constraints model). Exact signatures
  resolve through API_INDEX/PACKAGE_PARTITIONS/com.unity.ext.nunit_2.0.5.jsonl.
- License: NUnit framework is under NUnit license (permissive); Unity's redistribution wrapper remains Restricted per
  the rights matrix — metadata-and-link-only.
- Phase 4 relevance: test execution in the validation project runs against this assembly set; test results therefore
  exercise this package's contract directly.
