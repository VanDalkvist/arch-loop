# Changelog

## 7.0.2 — 2026-12-16

- Remove two stage/verdict schema guards already implied by the canonical stage branch, and two prose-substring tests that did not measure agent behavior. Retain the native contract scenarios and schema v3.
- Keep semantic validation rules in the shared review artifact contract; the ledger invokes that contract and owns persistence/recovery. Remove stale optional Python command and active plan references to the displaced test implementation.
- Preserve all historical receipt bytes and original evidence; no compatibility decoder or additional runtime. Full native verification remains open.

## 7.0.1 — 2026-12-16

- Replace the Python receipt tests with TypeScript and native Node.js test runner; use Ajv 8 Draft 2020-12 behind a small public structural validation function and explicit composition entrypoint.
- Remove the displaced Python test implementation, align active commands and workflow version reference, retain schema v3 and historical receipts unchanged.
- Document data flow, artifacts and guide/sensor/gate boundaries. Native execution status is recorded separately from source integration.

## 7.0.0 — 2026-12-16

- Breaking structured review receipt contract: schemaVersion 3 and workflow 7.0.0. One qualified ruleRef is shared by finding attribution and rule coverage, including exact source revision.
- Finalized Architecture Context Map owns a finite, frozen Review Evidence Set. Receipts cover only scope-relevant rules, local mandatory obligations, verification checks and assigned public journeys; no catalog-wide AP matrix.
- Separate rule applicability, obligation effect and assessment outcome. Advisory failures remain visible and may coexist with PASS; blocking failures prevent PASS.
- Define mapped, other, disputed and unresolved attribution with required rationale and support for local/workspace rule namespaces.
- Enforce circuit-specific coverage, exactly one row per golden journey class for product PASS, producer/finding identity consistency, and strict NOT_RUN semantics. Add field-level schema descriptions and a complete valid example.
- Extend native Draft 2020-12 contract tests. Keep the existing two circuits, fourteen workflow states, twelve skills and ledger ownership. Historical v1/v2 receipts remain immutable; no legacy decoder, new runtime or downstream EO integration.
- Tighten stage/circuit combinations and reserve top-level NOT_APPLICABLE for S4 discovery. Keep applicability and obligation effect independent, and add six complete PASS/FAIL/Other/disputed/incomplete/repeat examples with native test coverage.

## 6.1.0 — 2026-12-16

- Reconcile known prior in-scope findings before aggregate acceptance; preserve original identity, explicit unassessed/excluded evidence and linked verified closure using existing receipts and ledger. No new schema or registry.
- Product review evaluates user job, product intent and functional/experiential journeys, including public conversational agent workflows. Preserve black-box isolation and independent execution evidence.
- Execution consumes reviewed slices; remove duplicate planning and triage instructions. Ledger owns source retrieval, decision references and checkpoints; memory owns learning; orchestrator owns final reporting.
- Retain all twelve skills, two independent circuits and receipt schema v2. Historical artifacts unchanged.

## 6.0.0 — 2026-12-15

- Restore general code-review scope inside the existing architecture/code circuit; pin actual diff base/candidate and exclusions for change reviews.
- One verdict authority, explicit per-circuit versus aggregate acceptance, receipt schema version 2 with cross-field guards. Historical receipts remain immutable at their pinned schema revision.
- Explicit S10 persistence resume, conflict and lost-evidence outcomes; early blocked states retain real evidence only. Remove superseded reviewer verdict/output templates and historical v3 migration logic from active installers. Keep all twelve skill IDs and two circuits.
- Native schema tests exercise adversarial combinations; live independent agent acceptance remains a separate requirement.

## 5.0.0 — 2026-12-15

- Explicit review entry at S9 after context hydration; review-only always finalizes S10/S11 and returns control. Full improvement cycles retain scoped remediation after recording each terminal attempt. Ordinary development does not implicitly schedule S9.
- Common JSON review artifact for S4 and both S9 circuits, with candidate/coverage/evidence/identity and explicit incomplete outcomes; ledger owns durable receipts and checkpoint readback. Strict independent acceptance remains required. Existing twelve skill IDs and project-owned delivery policy remain.
- Review artifacts and transition behavior change together; install the complete matching skill pack. No CE runtime dependency, new workflow stage or downstream automatic export.

## 4.0.0 — 2026-12-15

- Breaking skill ID rename: `arch-loop`, `arch-review`, `arch-fix`, `arch-ledger`, `arch-memory`, `arch-orientation`, `arch-legacy-discovery`, `arch-scope-filter`, `arch-product-review`, `arch-context`, `arch-implementation-review`, `arch-slice-planning`. Install all twelve together. No aliases. Existing artifact paths, rule catalog ownership, workflow stages and required evidence remain unchanged.
- Existing installers relocate only the twelve retired skill IDs outside active skill discovery, preserving previous copies. Reinstall/restart your agent to pick up the new names. Structured findings are a separate design checkpoint.

## 3.1.3 — 2026-12-07

- Consume project-owned mechanical architecture diagnostics in the existing review and verification checkpoints. Distinguish candidate edges, graph coverage and execution failure; preserve portable policy ownership and independent acceptance. No required analyzer or extra state.

## 3.1.2 — 2026-12-07

- Close the mandatory local/workspace rule coverage gap in context, planning and review. Reconcile declared governing sources and dispositions before acceptance; align orientation and evidence output. No workspace-specific rules or new workflow stages.

## 3.1.1 — 2026-12-06

- Preserve mandatory inherited workspace and project architecture constraints in the existing Architecture Context Map, slice planning and implementation review. Verify source-owned criteria and fail acceptance on unresolved mandatory violations. No embedded workspace-specific architecture policy or new workflow state/artifact.

## 3.1.0 — 2026-12-05

- Context consumes semantic applicability and knowledge kind metadata when available and derives task-specific decision/evidence views. Planning and implementation review use the same pinned rule map and phase-relevant canonical bodies. No duplicated rule authority, new mandatory artifact, stage/state coupling, or change to the fourteen transition rows. Existing 1.x catalog readers remain supported.

## 3.0.0 — 2026-12-05

- Rename the distribution repository to Arch Loop and consolidate the three architecture-rule application skills from their last standalone 1.0.1 revision `ba8eb42a7fe6a677ac1f3be7c30cf50b9d54f048`. The full package now contains twelve independently callable skills under their existing IDs. One source revision and installation; the selected architecture policy stays external. State graph and skill contracts unchanged. Old separate distribution is superseded.

## 2.0.1 — 2026-12-05

- Restore policy ownership: the loop delegates architecture decisions and evidence methods to required skills and consumes their artifacts/verdicts. Remove embedded AP-specific requirements and copied execution criteria; preserve MUST dispatch, state transitions, reviewed plan, scope filter and independent verification circuits. Generic fix and product outcome methods retain their own responsibilities.

## 2.0.0 — 2026-12-04

- Extract S5 scope filtering into independent `arch-improvement-scope-filter` skill; mandatory dispatch with explicit Scope Decision.
- S6 requires READY; scope changes return to S5. Missing dependency or decision blocks planning.
- Breaking installation contract: install all nine skills together. Preserve project-owned delivery and existing verification gates.


## 1.0.0 — 2026-12-04

First explicit major workflow version; previous repository revisions had no tracked version metadata. SemVer applies to the portable state machine contract: MAJOR incompatible state/required artifact changes, MINOR compatible capability additions, PATCH compatible corrections. Update VERSION, README version and changelog together.

- Delivery and version-control policy belongs to the target project.
- Two-phase architecture context: preflight before intent/research, final map afterward.
- S5 includes Pareto and ordered five-step scope reduction before planning; review-only exit.
- Evidence gate checks actual change set and wiring using the recorded source revision.
- Preserves independent architecture/product verification, critical invariants, and explicit blocked status.
