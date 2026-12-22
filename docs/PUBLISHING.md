# Publishing a future GitHub knowledge-base release

GitHub is the canonical storage and retrieval surface. Do not publish new evidence to an external object store as part of the standard release process.

## Release layout

Each release is immutable:

```text
knowledgebase/
  channels/stable.json
  releases/<version>/
    LLM_ENTRY_POINT.md
    manifest.json
    catalog/
      master-index.json
      evidence-types.json
      packages/
        index.json
        <package-id>.json
    evidence/
      ...
```

## Release procedure

1. Prepare the release directory locally. Preserve package-relative layout and all provenance and rights metadata.
2. Generate one package catalogue per package ID, a package index, category/master index, evidence-type index, and the GitHub-native file manifest.
3. Record each checked-in file's exact repository path, byte size, and Git blob object ID. Do not label a Git blob SHA-1 as a SHA-256 hash.
4. Validate that every manifest path exists in the staged tree and that the blob ID and byte size match the file content.
5. Run `python tools/verify_knowledgebase.py` after the files are committed or staged in a full local repository.
6. Run the local search tests against representative package, API, construction, workflow, and rights queries.
7. Commit the new immutable `knowledgebase/releases/<version>/` tree.
8. Update `knowledgebase/channels/stable.json` and `manifest/latest.json` only after verification.
9. Update `docs/RELEASE_HISTORY.md` and the root README if release scope or instructions changed.

## Non-negotiable rules

- Do not overwrite prior release directories.
- Do not use Git LFS for the current metadata/evidence corpus unless a future asset genuinely exceeds ordinary Git suitability and the operator explicitly approves it.
- Do not commit secrets or private tokens.
- Do not remove or weaken record-level rights metadata.
- Never claim a release is verified until the verifier passes.
- Preserve an old release so prior citations and builds remain reproducible.