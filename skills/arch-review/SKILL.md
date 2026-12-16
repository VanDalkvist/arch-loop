---
name: arch-review
description: Use when reviewing an existing codebase for an arch-improvement cycle where findings must be severity-ranked, architecture-aware, product-aware, and separated from style-only observations.
---

# Arch Review

## Purpose

Find defects worth acting on. Lead with impact, not taste.

## Review Scope

Review against:

- Product/user journey failures.
- Correctness and data integrity.
- Security, secrets, privacy, and unsafe side effects.
- Public contracts: APIs, CLIs, schemas, events, files, provider DTOs.
- Architecture gates from the current Architecture Context Map.
- Error handling, config validation, observability, and operability.
- Tests that are missing around changed or risky behavior.

## Mechanical architecture evidence

When a project or its workspace declares an executable architecture sensor, invoke its source-owned public command during the existing review of the affected graph. Read the applicable rule configuration, source revision, scan coverage, exclusions and actual diagnostics. Use findings as candidates: inspect the concrete dependency edge, owning public contract and runtime versus type-only or test-only relationship. Retain observed paths and rule IDs in the existing findings and evidence artifacts. Report execution failure or incomplete graph coverage separately from architecture findings. A clean sensor report supports only the rules and graph actually evaluated. Re-run the relevant sensor at a coherent verification checkpoint when a selected fix changes its graph. Preserve native project tests and independent S9 evidence. Prefer one scoped execution; keep expensive audits outside routine edits and avoid duplicate analyzers. Sensor adoption and specific tools remain governed by the project or workspace; no new state or mandatory tool dependency.

## Technical failure evidence gate

For each technical failure, establish the cause before recommending a repair. Use `superpowers:systematic-debugging` where available, following project policy. In dependency/integration failures resolve the actual version, platform and provider; search public upstream documentation, issue trackers/discussions, release notes and pinned source/tests for the exact sanitized symptom. Apply any project rule requiring this search for every failure. Record source URLs, observed evidence, a root-cause hypothesis and the smallest discriminating reproduction in the existing finding/plan/ledger. If search or the runtime is unavailable, state that limitation and distinguish verified local evidence from hypotheses. Protect secrets/private payloads in search and repros.

Prefer the supported native path; demonstrate a missing capability before proposing an adapter, wrapper or fallback. Use the appropriate upstream skill/reference for the affected technology. Keep domain and integration ownership explicit. Contain urgent harm first; do not repeat uncertain side effects. Return evidence to S5/S6 before broadening scope.

## Resource regression evidence gate

For changes affecting resource consumption, apply the relevant architecture rules from the Architecture Context Map and the target project's operating contract. Require fresh, risk-proportionate evidence for the changed path before accepting a fix or scaling expensive operations. Record observed costs, verification scope and unresolved evidence gaps in the existing finding or ledger. Preserve the established failure and reconciliation contracts.

## Structured review artifact

Own the single S4 discovery receipt, including the architecture review contribution. For S9, supply this skill's general code-review scope and evidence gates within the architecture/code circuit; `arch-implementation-review` owns that circuit's original receipt. Both S9 producers use the schema v3 [review artifact contract](references/review-artifact.md) and its [JSON Schema](references/review.schema.json). Produce original structured findings and coverage directly from evidence. Coverage contains exactly one row for each item assigned to this circuit in the frozen Review Evidence Set. Use the same qualified `ruleRef` in finding links and rule coverage; do not generate a catalog-wide AP matrix. Own the finding identity, severity, triage and prior-finding reconciliation method in the common contract. The caller allocates review/round identity and applies the aggregate gate; `arch-ledger` owns retrieval and persistence. Preserve existing severity and fix decision semantics; separate finding confirmation, identity and disposition. Standalone review may use the same contract.

## Finding Format

Use the original structured receipt for findings. Human-readable reports show the stable finding ID, title, severity, impact, concise evidence reference and current disposition as a projection of that receipt.

Severity:

- P0: catastrophic impact such as data loss, credential leak, irreversible unauthorized destructive side effect, severe security issue or an unbounded hang.
- P1: broken core behavior or primary journey, false-success acknowledgement without delivered result, public contract regression, critical architecture boundary violation.
- P2: real defect with bounded blast radius or missing verification around risky behavior.
- P3: maintainability issue, confusing structure, weak naming, style, or optional cleanup.

## Fix Decision Rules

Fix now when the finding is P0-P2, the repair is bounded, and verification is available.

Log only when the issue is style, broad refactor, speculative design, unclear value, or too large for the current cycle. Deferral of a confirmed P0–P2 does not close it or permit acceptance of the affected scope.

Block when the fix needs product approval, architecture change, secret handling, data migration, external side effects, or destructive operations.

## Verdict and output

Use the [shared review artifact contract](references/review-artifact.md) for all review verdicts, including standalone review. Render the human-readable findings from the original evidence; do not maintain a separate status policy or reclassify findings for presentation.

## Guardrails

- Do not report style as a bug unless it creates a real maintenance or user risk.
- Do not accept passing tests as proof of architecture compliance.
- Do not recommend a rewrite when a boundary-preserving slice would solve the defect.
- Do not hide assumptions. If evidence is missing, say so in the finding.
