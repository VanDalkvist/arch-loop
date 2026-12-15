# Arch Loop 4.0 — skill naming cutover

Status: selected and scoped; implementation pending. Starting revision 50163b148b9850c14be1db0ae70f2f412d1f66bb, distribution VERSION 3.1.3. The owner requested the entry point `arch-loop` and concise `arch-*` skill IDs. Architecture context: portable workflow, external rule catalog, project-owned delivery; preserve state graph, evidence gates, and independently callable skills. MAIN-001/Development-first: main cutover, no compatibility aliases. MOD-001: change names only, retain responsibility boundaries. Native-first: retain existing skill distribution and installers.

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

- [ ] Rename all 12 directories/frontmatter, rewrite references, bump 4.0.0.
- [ ] Verify 12 exact IDs, same responsibilities/14 state rows, relative links, scanner mode, no active old invocation.
- [ ] Update existing installation commands for exact retired ID cleanup (preserve customized content outside active discovery); verify focused install/update twice and unrelated skill preserved when local execution is available.
- [ ] Update known active downstream consumers and distribution; record unavailable host/runtime checks separately.
- [ ] Structured format design review: preserve generic review output and source ownership; evaluate original findings and evidence, state and cross-review identity, rule version/provenance, explicit no-match/uncertain, deterministic validation/projection and a real acceptance fixture. Implementation excluded until review decision.
