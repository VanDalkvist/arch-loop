# Review Receipt Schema v3 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make every new Arch Loop review receipt structurally clear and semantically verifiable against the exact Arch Rules and finalized review context.

**Architecture:** JSON Schema remains the single structural contract. A shared qualified `ruleRef` is used by findings and rule coverage. The Architecture Context Map owns the selected Review Evidence Set; arch-ledger validates that set against actual receipt coverage and the pinned catalog. Canonical rule meaning stays in the source catalog. Historical receipt bytes remain immutable.

**Tech Stack (current):** JSON Schema Draft 2020-12, Node.js/TypeScript, Ajv 8, native node:test, Markdown and GitHub source.

**Spec:** [docs/structured-findings-review.md — Receipt v3 design decision](../../structured-findings-review.md#receipt-v3-design-decision--2026-12-16).

## Global Constraints

- MAIN-001: develop directly on `main`; no feature branch or worktree. This explicit workspace-wide owner instruction controls over generic Superpowers branch guidance.
- Development-first: replace the active v2 contract directly; preserve historical receipts and their original revisions.
- MOD-001: keep rule identity and validation ownership explicit; no new module, service or dependency.
- NATIVE-001: use native JSON Schema Draft 2020-12 and the existing validator; no custom validator runtime without demonstrated need.
- Keep twelve Arch Loop skills, fourteen workflow states, two independent review circuits and existing ledger ownership.
- New receipts use schemaVersion 3; workflow release is 7.0.0. No active legacy decoder or back-compat layer.
- No exhaustive AP matrix, EO export/cutover, historical backfill, deployment or external side effect.

## Review Focus

- Unknown, reserved, archived-as-active, wrong-revision and wrong-source AP references.
- The same qualified rule identity used in finding attribution and coverage.
- Mapped, local-only, Other, disputed, and unresolved attribution with distinct reasons.
- Advisory rule failure retained alongside PASS; blocking failure prevents PASS.
- Expected coverage limited to the frozen, scope-relevant Review Evidence Set; missing expected checks prevent PASS.
- Product PASS includes the three golden journey classes; NOT_RUN remains distinguishable from a complete empty review.

## Frozen Architecture Context Map and Review Evidence Set

- Stage: `mvp`, per the current workspace stage policy. The repository's public GitHub URL alone does not establish production stage.
- Arch Rules baseline: `1.1.1` at `7071d05cb9c099e42f3923111700401cc0dbfe65`. Read `policy.md`, `catalog.json`, `index.json`; reviewed metadata for all 65 active APs and the full bodies of selected rules.
- Workspace policy source: `VanDalkvist/projects-home` at `844b7481a7d1338eaec1eda868cd51295df19cf6`.
- Mandatory local gates:
  - `MAIN-001`: direct development on `main`; no feature branch. Source `projects-home/.agents/policy/development/AGENTS.md#MAIN-001`.
  - `Development-first`: update the active contract directly, no compatibility decoder or legacy path; preserve historical receipts. Source `projects-home/.agents/policy/development/AGENTS.md#development-first`.
  - `MOD-001`: preserve ownership and explicit public contracts; this documentation/skills repository needs no synthetic `modules/` tree. Source `projects-home/.agents/policy/architecture/AGENTS.md#mandatory-modularity-invariant`.
  - `NATIVE-001`: use Ajv's native Draft 2020-12 validator; no custom validator runtime. Source `projects-home/.agents/policy/knowledge/AGENTS.md#native-001`.
- Local policy evidence assigned to architecture/code, all under namespace `projects-home` at revision `844b7481a7d1338eaec1eda868cd51295df19cf6`:
  - `MAIN-001`: `projects-home/.agents/policy/development/AGENTS.md#MAIN-001`.
  - `Development-first`: `projects-home/.agents/policy/development/AGENTS.md#development-first`.
  - `MOD-001`: `projects-home/.agents/policy/architecture/AGENTS.md#mandatory-modularity-invariant`.
  - `NATIVE-001`: `projects-home/.agents/policy/knowledge/AGENTS.md#native-001`.
- Selected rule evidence assigned to architecture/code:
  - `AP-012` (`critical`, blocking): validate receipt inputs at the trusted boundary; exact path `rules/contracts/AP-012.md`.
  - `AP-015` (`guideline`, advisory): keep the contract minimal; exact path `rules/modularity/AP-015.md`.
  - `AP-018` (`baseline`, blocking at mvp): keep the schema and authoring instructions clear; exact path `rules/modularity/AP-018.md`.
  - `AP-019` (`baseline`, blocking at mvp): assess the schema's size above the attention threshold; it remains one cohesive public contract, and splitting its definitions/examples would add external-reference and packaging coupling without separating ownership; exact path `rules/modularity/AP-019.md`.
  - `AP-026` (`critical`, blocking): treat the receipt as a versioned public contract with contract tests; exact path `rules/contracts/AP-026.md`.
  - `AP-028` (`baseline`, advisory before its prod threshold): deterministic, layer-appropriate tests; exact path `rules/verification/AP-028.md`.
  - `AP-050` (`critical`, blocking): explicit status/enum contract and valid transitions; exact path `rules/contracts/AP-050.md`.
  - `AP-056` and `AP-057` (`baseline`, advisory before prod threshold): risk-proportionate and deterministic test evidence; exact paths `rules/verification/AP-056.md` and `AP-057.md`.
  - `AP-072` (`critical`, blocking): keep complex gate semantics explicit and testable; exact path `rules/modularity/AP-072.md`.
  - `AP-076` (`critical`, blocking): evidence must establish the actual assessed result; reject hollow receipts and tautological tests; exact path `rules/verification/AP-076.md`.
  - Each AP reference uses namespace `arch-rules` and baseline revision above.
- Applicability exclusions: APs for database/storage transactions, auth/tenancy, network integrations, asynchronous delivery, frontend/UI, runtime composition, migrations and deployment were reviewed against their `appliesWhen` metadata and excluded because this slice changes a portable schema/skill contract only. `AP-046` remains below its prod threshold; `AP-075` has no new multi-package system or protocol migration; `AP-011` has no changed module boundary; `AP-021` has no executable entrypoint change; `AP-022` has no application exception-mapping change; `AP-073` has no dynamic registry/configuration; `AP-077` has no remote-persistence implementation change.
- Architecture verification checks:
  - `schema-v3-native-validation`: exact Draft 2020-12 validation of the schema and every embedded example.
  - `receipt-v3-negative-controls`: adversarial cross-field mutations for stage/circuit, verdict, applicability, requirement, mapping and completion.
  - `historical-receipt-integrity`: historical v1/v2 receipt blobs remain unchanged.
  - `producer-contract-alignment`: context, orchestrator, ledger and both reviewer instructions agree on the same contract.
- Product journey assignment:
  - `happy_path`: an agent performs the public review workflow and returns a complete, scope-matched receipt with meaningful evidence.
  - `empty_state`: a real no-findings review still assesses its frozen coverage and returns `findings=[]`.
  - `error_recovery`: unavailable reviewer/evidence yields `BLOCKED`/`NOT_RUN` with an explicit gap and no fabricated PASS or execution evidence.
- The lead freezes this set in this plan before any S9 dispatch. Architecture receives the rule/local/verification rows; product receives only the three public journey rows and sanitized expected outcomes.


---

## S5 — Scope Decision

**Status: READY.** The five findings from receipt contract review 06 are retained because they converge on one public contract and its producer/consumer instructions:

- R01 — shared qualified rule reference and exact source/revision validation.
- R02 — explicit expected coverage set from Architecture Context Map, with no catalog-wide matrix.
- R03 — precise attribution states, local namespaces and rationale.
- R04 — separate rule obligation from assessment outcome and aggregate verdict.
- R05 — field-level descriptions and schema-valid examples.

**Simplest path:** one schema v3, one shared artifact contract, and focused edits to the existing context/ledger producer-consumer guidance. Keep the existing native validator and semantic validation boundary. Do not add a standalone validator, registry, runtime, third reviewer, new workflow state, downstream exporter or history migration. Defer independent agent behavior evaluation to the existing R06 acceptance gate; do not claim it from static tests.

## S6–S7 — Implementation Slices

### Task 1: Lock the v3 schema with adversarial tests

**Files:**
- Modify: `tests/review-contract.test.ts` (active; previous test source is in Git history)
- Modify: `skills/arch-review/references/review.schema.json`

**Interfaces:**
- Produces: schemaVersion 3; shared `$defs.ruleRef`; distinct rule/journey/verification coverage shapes; explicit finding attribution reason; rule requirement effect; valid schema examples.
- Consumes: Draft 2020-12 native validator and existing receipt contract.

- [x] Add adversarial tests for v3 fixtures, rule refs, mapping states, advisory-vs-blocking verdicts, product journeys, stage/circuit pairing, applicability/requirement independence and embedded examples.
- [ ] Run the existing suite and observe the expected failures against v2.
- [x] Implement the v3 schema guards and six complete examples.
- [ ] Run the focused contract tests and the complete existing test command.

### Task 2: Specify context coverage and semantic validation

**Files:**
- Modify: `skills/arch-review/references/review-artifact.md`
- Modify: `docs/structured-findings-review.md` (this decision addendum)

**Interfaces:**
- Consumes: v3 schema and exact baseline/context references.
- Produces: unambiguous producer instructions, frozen expected evidence set, catalog resolution and mapping rules, PASS/FAIL/BLOCKED semantics.

- [x] Document field ownership, source/revision, nullability and enum semantics in the shared artifact contract and schema annotations.
- [x] Document the finite Review Evidence Set, coverage matching and frozen assignment in the shared contract and context map instructions.
- [x] Document semantic validation ownership, stage/circuit pairing and product black-box limits.
- [x] Embed six complete examples (PASS, FAIL, Other, disputed, incomplete and repeat review) and add a native validator test for every embedded example.

### Task 3: Version, validate and preserve continuity

**Files:**
- Modify: `VERSION`, `README.md`, `CHANGELOG.md`.
- Modify: `docs/arch-improvement/review-log.md`, `docs/arch-improvement/memory.md`.
- Create: v3 architecture and product terminal receipts under `docs/arch-improvement/reviews/`.

- [x] Confirm workflow 7.0.0 and record the breaking schema v3 semantics; `VERSION` and the README were already at 7.0.0.
- [ ] Validate the exact candidate schema and every embedded example with Draft 2020-12.
- [x] Confirm historical v1/v2 receipt paths are untouched by the candidate diff. Native adversarial suite execution remains pending.
- [x] Perform scoped source review and record independent architecture/product execution as NOT_RUN when no independent host is available.
- [x] Persist both terminal receipts, ledger and memory; verify exact Git readback.

## Historical execution boundary — round 07

The source edits are being made directly on `main` as required by MAIN-001. This session has authorized GitHub read/write access but no checkout or repository test runner; `git clone` failed because the execution environment could not resolve GitHub, and the repository has no existing Actions workflow. JSON parsing and source-level checks can be performed through the GitHub connector, but native Draft 2020-12 validation and the Python test suite remain unexecuted. Keep those gates open and record both independent S9 circuits as `NOT_RUN` if no independent host is available. Do not claim schema validation, behavioral acceptance or PASS from source inspection alone.

Source-level checks on frozen source candidate `61e75f0855a44adca5aeea0f4622736df2fc207a`: schema JSON parses; schemaVersion is 3; six example IDs are unique; S9 circuit and S4-only top-level NOT_APPLICABLE guards are present; the unknown-applicability rule no longer overwrites requirement; all 12 skills remain. The source diff from base `195c837e0cf41a18621ab1674f2fb42a6c9cad73` is limited to the schema, contract tests, shared artifact instructions, structured-findings decision, this plan and changelog; no historical receipt was modified. A separate Python `jsonschema` 4.26.0 Draft 2020-12 probe validated the new cross-field fragments and 11 targeted cases (11/11). This is fragment-level verification only: the exact full schema, six embedded examples and all 35 repository test methods have not been run through the repository's native suite.

S9/S10 records are now persisted: [architecture receipt](../arch-improvement/reviews/2026-12-16-review-receipt-v3-07-architecture.json) and [product receipt](../arch-improvement/reviews/2026-12-16-review-receipt-v3-07-product.json) both read back with exact Git blob hashes `0ea837d9683cca7674e629e97f763ebac45bac2e` and `12cd1b9090e4a5f15d23e779f01633b7b461c81a`. The [review ledger](../arch-improvement/review-log.md#2026-12-16-review-receipt-v3-07) and [memory lesson](../arch-improvement/memory.md#2026-12-16--receipt-v3-cross-field-guards-and-verification-boundaries) also read back byte-identically. All 12 pre-existing historical receipt blobs remain unchanged. S9 architecture and product are both `NOT_RUN`; aggregate acceptance remains BLOCKED. S10 persistence/readback is PASS; S11 learning is recorded; S12 retains the native-suite and independent-review gaps.

## Current Status

**Status: BLOCKED** Source implementation, documentation, context map and durable records are committed on `main`. S10 persistence/readback and S11 learning are complete. Native full-schema validation and independent S9 architecture/product execution remain open; no acceptance PASS is claimed.

## S8–S12 — Completion Contract

- Every changed contract has a failing test observed before implementation and a passing test afterward.
- Full native schema suite passes; all schema examples validate; negative controls reject malformed combinations.
- The design contains no static AP enum, no all-AP matrix, no custom runtime, no additional review stage and no duplicated rule catalog.
- Existing state graph and twelve skill identities are unchanged.
- Historical receipts are byte-identical.
- S9 architecture and product outcomes retain actual provenance; no independent PASS is claimed without independent execution.
- S10 persistence/readback and S11 learning are verified; S12 reports remaining behavioral acceptance gaps.

## Follow-up — Node.js/TypeScript toolchain correction (7.0.1)

Owner requested replacement of incidental Python. Workspace development policy at 810918d05c6d2514e86663ce05d33a29d8c93acd explicitly prefers JS/TS/Node for ordinary automation; MAIN-001, Development-first, MOD-001, NATIVE-001 and DEP-001 apply. Active test source is now tests/review-contract.test.ts, using native node:test and Ajv 8 Draft 2020-12. The earlier Python verification statements above are historical; superseded commands and unexecuted Python test tasks no longer apply to new work. The schema and historical receipt blobs are unchanged. The public structural sensor takes schema and data explicitly; composition handles file/process effects. See [data flow and sensor boundaries](../../review-pipeline.md). Native source test cases preserve the prior contract scenarios and add a non-mutation/error-result check. Node 22.16/npm 10.9.2 available in current isolated host; npm registry and GitHub DNS fail (EAI_AGAIN / could not resolve host), Ajv is absent. Native full suite and independent behavior remain NOT_VERIFIED until an actual compatible execution. No Python fallback, synthetic lockfile or independent PASS.

## Active cleanup — 7.0.2

Removed redundant stage/verdict conditions already implied by the first schema branch, two prose-substring tests, duplicated ledger semantics and the optional Python command. Current Node suite has 34 named test cases. The earlier round-07 evidence remains historical. Current command: `npm test`; full native execution and independent acceptance are unverified. No new workflow states, validators or fallback paths.
