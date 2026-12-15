# Arch Loop 4.0 — skill naming cutover

Status: naming cutover implemented and scoped checks passed; structured-output design reviewed. Host activation remains unverified. Starting revision 50163b148b9850c14be1db0ae70f2f412d1f66bb, distribution VERSION 3.1.3. The owner requested the entry point `arch-loop` and concise `arch-*` skill IDs. Architecture context: portable workflow, external rule catalog, project-owned delivery; preserve state graph, evidence gates, and independently callable skills. MAIN-001/Development-first: main cutover, no compatibility aliases. MOD-001: change names only, retain responsibility boundaries. Native-first: retain existing skill distribution and installers.

| Old ID | New ID |
|---|---|
| arch-improvement-loop | arch-loop |
| arch-improvement-review | arch-review |
| arch-improvement-fix | arch-fix |
| arch-improvement-ledger | arch-ledger |
| arch-improvement-memory | arch-memory |
| arch-improvement-orientation | arch-orientation |
| arch-improvement-legacy-discovery | arch-legacy-discovery |
| arch-improvement-scope-filter | arch-scope-filter |
| arch-improvement-product-review | arch-product-review |
| arch-rules-context | arch-context |
| arch-rules-implementation-review | arch-implementation-review |
| arch-rules-slice-planning | arch-slice-planning |

Scope decision READY for rename; structured finding format is a separate design review, no new schema or workflow behavior in this release. S7: breaking skill IDs justify 4.0.0, update VERSION/README/changelog together; preserve historical artifact directories and receipts (immutable provenance), external baseline name and URLs. Remove old source paths, rewrite all active internal dispatch and relative links including bundled references. Existing install scripts handle explicit named retired copies safely outside discovery; preserve other installed skills. Consumer distribution manifests/loaders must migrate in their own source, including private packaged envelopes. Do not copy private names, data or instructions into this public package.

- [x] Rename all 12 directories/frontmatter, rewrite references, bump 4.0.0.
- [x] Verify 12 exact IDs, same responsibilities/14 state rows, relative links, scanner mode, no active old invocation.
- [x] Update existing installation commands for exact retired ID cleanup (preserve customized content outside active discovery); verify focused install/update twice and unrelated skill preserved when local execution is available.
- [x] Update known active downstream consumers and distribution; record unavailable host/runtime checks separately.
- [x] Structured format design review: preserve generic review output and source ownership; evaluate original findings and evidence, state and cross-review identity, rule version/provenance, explicit no-match/uncertain, deterministic validation/projection and a real acceptance fixture. Implementation excluded until review decision.

## Verification receipt

- Source rename commit 35f8998f9da7267fc246d5f61e4675a309527748. Read-back: twelve paths and matching frontmatter; no retired invocation in active skill text; all relative skill links resolved; 14 state rows; scanner retained executable mode and identical blob 080ec55531804417839890914d4b8837c5505f31. VERSION and workflow contract 4.0.0.
- Both installer shell scripts reconstructed byte-for-byte from Git blobs, verified with git hash-object (Codex cb505101c34ea66b7a7f3ecbef6b94a60ddb0c9b, Claude 17953458e573a5874c044464ff8a02647bc4425e); isolated fixture directory with all 12 old IDs, 12 new IDs, unrelated skill: migration, second run, exact old-content preservation and backup collision fail-safe PASS on both. Actual user-machine installation NOT_RUN; fixture is not a full agent invocation. No active aliases.
- Known distribution consumer maps/loaders and bootstrap references updated by their respective owners; source renderer exercised against its exact updated source map in V8 (32 loaders, 12 architecture, no membership/locator mismatch); published private distribution read-back verified all 12 new envelopes byte-identical to generated content, all 12 retired envelopes absent; unaffected package inventory retained. Runtime activation on an already-open agent session NOT_RUN. Historical artifact paths/receipts retained. Search of other consumers is bounded by accessible indexing; no assertion of portfolio-wide exhaustive coverage.
- [Structured findings review](../../structured-findings-review.md): 4 P1 and 1 P2 contract/coverage findings, proposed source-first next release. Design only; no new schema, producer output change or downstream activation. Independent implementation/product acceptance NOT_RUN.
