---
name: arch-fix
description: Use when an arch-improvement review has selected bounded findings for repair and the agent must patch only reasonable defects while preserving architecture boundaries and verification integrity.
---

# Arch Fix

## Purpose

Repair selected findings without turning the review into a cleanup spree.

## Preconditions

Before editing:

- The finding is marked `fix-now`.
- The relevant architecture context and source-of-truth docs are known.
- The change is bounded to a behavior, contract, boundary, or verification gap.
- Existing unrelated worktree changes have been identified and will not be reverted.

## Fix Flow

For every new technical failure, including verification failures, apply the technical failure evidence gate in `arch-review` before a further fix or rerun. Use upstream-first diagnosis and `superpowers:systematic-debugging` where available; record the result in the existing plan/ledger. Re-enter triage/planning if cause, scope or ownership changes. Preserve the original failure and verify the smallest real native reproduction before a full run.

1. Consume the selected, already reviewed slice and its acceptance evidence from the saved plan. Inspect its actual scope and existing completion evidence; skip only demonstrably completed work. If the slice or required outcome materially changes, return to S5/S6/S7 as applicable before further edits. Do not derive a second plan during execution.
2. For behavior changes and bugfixes, use `superpowers:test-driven-development` and the acceptance evidence in the reviewed plan, derived from applicable canonical rules:
   - Write or update the smallest behavioral test that exposes the problem.
   - Run a behavioral check that observes the intended result; follow the plan's evidence contract.
   - Run it and confirm the expected failure.
   - Implement the smallest boundary-preserving fix that delivers the intended behavior.
   - Rerun the targeted test.
3. For non-code fixes such as docs or config examples, define a concrete validation command or inspection check.
4. Run the scoped native/implementation checks specified by the reviewed slice. Use applicable `arch-implementation-review` methods for local boundary evidence; the independent S9 circuit remains separate.
5. Run broader verification only when the change touches shared behavior or public contracts.
6. Send every skipped or deferred item to the ledger with the reason.

## Context-Preserving Remediation (Resume-Loop)

When addressing defects returned from the S9 verification gate:

- Resume the existing implementer session when the host supports it. Pass the original finding IDs and evidence, candidate scope, reproduction, and any reviewer draft patch.
- If that session is unavailable, recover the reviewed plan, receipts and current candidate before an authorized implementation continuation. Do not invent a resumed session or repeat completed work.
- **Reviewer Drafts / Oracle Gate:** If a reviewer proposed a candidate draft patch, the implementer evaluates and tests it. Record source remediation only when the reviewed acceptance check confirms the intended result without regressions; independent closure follows the shared review contract. For non-code changes use the reviewed concrete inspection or native validation check.

## Reasonable Patch Standard

Patch:

- Incorrect behavior.
- Broken or ambiguous public contracts.
- Missing validation that can cause runtime failure.
- Architecture boundary violations with concrete impact.
- Missing tests around a fixed defect.
- Security, privacy, or secret-handling issues.

Do not patch by default:

- Formatting preferences already covered by tooling.
- Renames without user or architecture value.
- Optional abstractions.
- Large refactors that only make the code feel cleaner.
- Unrelated failures discovered while testing, unless they block verification; log them separately.

## Verification Evidence

Every fix must end with:

- Tests or smoke checks run.
- Architecture gates checked.
- Files changed.
- Residual risk.

If verification cannot be run, state why and log the unverified risk.
