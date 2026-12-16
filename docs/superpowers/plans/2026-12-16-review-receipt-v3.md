# Review Receipt Schema v3 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make every new Arch Loop review receipt structurally clear and semantically verifiable against the exact Arch Rules and finalized review context.

**Architecture:** JSON Schema remains the single structural contract. A shared qualified `ruleRef` is used by findings and rule coverage. The Architecture Context Map owns the selected Review Evidence Set; arch-ledger validates that set against actual receipt coverage and the pinned catalog. Canonical rule meaning stays in the source catalog. Historical receipt bytes remain immutable.

**Tech Stack:** JSON Schema Draft 2020-12, existing Python `jsonschema` test dependency, Markdown and GitHub source.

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
- Modify: `tests/test_review_contract.py`
- Modify: `skills/arch-review/references/review.schema.json`

**Interfaces:**
- Produces: schemaVersion 3; shared `$defs.ruleRef`; distinct rule/journey/verification coverage shapes; explicit finding attribution reason; rule requirement effect; valid schema examples.
- Consumes: Draft 2020-12 native validator and existing receipt contract.

- [ ] Write failing tests for the v3 fixture, rule refs, mapping-state combinations, advisory-vs-blocking verdicts, product journey classes, and schema examples.
- [ ] Run the existing suite and observe the expected failures against v2.
- [ ] Implement the minimal v3 schema and complete examples.
- [ ] Run the focused contract tests and the complete existing test command.

### Task 2: Specify context coverage and semantic validation

**Files:**
- Modify: `skills/arch-review/references/review-artifact.md`
- Modify: `docs/structured-findings-review.md` (this decision addendum)

**Interfaces:**
- Consumes: v3 schema and exact baseline/context references.
- Produces: unambiguous producer instructions, frozen expected evidence set, catalog resolution and mapping rules, PASS/FAIL/BLOCKED semantics.

- [ ] Document exact field ownership, source, revision, nullability and enum semantics.
- [ ] Document how Architecture Context Map expresses the finite Review Evidence Set and how coverage rows match it.
- [ ] Document the semantic validation sequence and product black-box limits.
- [ ] Include complete examples in the schema and test every example against Draft 2020-12.

### Task 3: Version, validate and preserve continuity

**Files:**
- Modify: `VERSION`, `README.md`, `CHANGELOG.md`.
- Modify: `docs/arch-improvement/review-log.md`, `docs/arch-improvement/memory.md`.
- Create: v3 architecture and product terminal receipts under `docs/arch-improvement/reviews/`.

- [ ] Bump workflow to 7.0.0 and record breaking schema v3 semantics.
- [ ] Validate the exact candidate schema and every embedded example with Draft 2020-12.
- [ ] Re-run adversarial structural controls and confirm historical v1/v2 receipt blobs remain unchanged.
- [ ] Perform scoped architecture/code review; record independent architecture/product execution as NOT_RUN when unavailable.
- [ ] Persist both terminal receipts, ledger and memory; verify exact Git readback.

## S8–S12 — Completion Contract

- Every changed contract has a failing test observed before implementation and a passing test afterward.
- Full native schema suite passes; all schema examples validate; negative controls reject malformed combinations.
- The design contains no static AP enum, no all-AP matrix, no custom runtime, no additional review stage and no duplicated rule catalog.
- Existing state graph and twelve skill identities are unchanged.
- Historical receipts are byte-identical.
- S9 architecture and product outcomes retain actual provenance; no independent PASS is claimed without independent execution.
- S10 persistence/readback and S11 learning are verified; S12 reports remaining behavioral acceptance gaps.
