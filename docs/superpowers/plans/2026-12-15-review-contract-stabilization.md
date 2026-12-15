# Stabilize explicit review and remove superseded contract text

**Goal:** repair AL-5-R01–R05; retain R06 as an actual behavioral acceptance obligation. Owner authorized repairs and removal of displaced instructions. Baseline 5.0.0 at 8589532e6527650119f1b523411a7797a1ba428e. [Audit and triage](../../arch-improvement/review-log.md#ai-psychiatry-audit--repair-scope-for-round-02-2026-12-15).

## S1–S5 — context and scope
Existing memory and ledger, source contracts and prior comparison recovered. Workspace 3d96486 (MAIN-001, Development-first, MOD-001, NATIVE-001 and review policy previously read in this continuing thread; head unchanged). Stage mvp. Baseline 1.1.1 @ 7071d05: AP-012/050 input/status integrity; AP-015/018 single contract and local change; AP-075/076 behavioral acceptance. No new runtime or storage service. Other runtime/data/stack gates outside this portable documentation/schema change; actual independent full applicability review remains open. CE @ 6ac8fc3: scope (explicit base), modes-and-output (coverage and verdict separation), finish-input (recoverable original returns). Adopt these patterns in existing owners. No external peer, duplicate circuit or CE dependency. Scope filter READY for bounded source repair; live agent proof remains required.

## S6 — one slice
- [x] Add failing negative cases for four structural contradictions and product-only journey/duplicate coverage, candidate range, invalid producer, unresolved blocking findings. Use native jsonschema; verify old schema rejects valid new contract only because version changes, and reproduce old loopholes separately. No custom validator.
- [x] S9: dispatch arch-review + arch-implementation-review in one architecture/code circuit, product circuit stays black-box. Explicit change base, candidate, exclusions, trust governing policy; whole repo distinct. Restore actual diff check. Preserve two independent circuits.
- [x] Shared contract owns verdict/coverage semantics; remove displaced PASS/FAIL definitions and duplicate output formats from review skills. Keep standalone method and human-readable projection. New source schema version 2 (breaking scope fields), workflow 6.0.0; immutable historical receipts retain their original pinned schema. No compatibility decoder.
- [x] S10: capture existing recovery locator/bytes, explicit same-round S10 resume, lost-source terminal outcome, early-blocked states with no invented receipts; S11 checkpoint only when evidence available. Preserve existing ledger/memory authority.
- [x] Update README, install guidance, changelog, active consumers; remove old v3 installer migration machinery from source, preserve user data and historical research/receipts. Check source, schema, tests, links, isolated installation fixture and canonical consumer loaders; record available evidence through S10/S11.
- [ ] Independent behavioral acceptance (R06): observe actual fresh agent invocation and terminal persistence, ordinary development excluding S9, interrupted S10 recovery, repeated review and full-cycle follow-up. Remains NOT_RUN.

## S7 — plan review
One coherent source cutover; no added review depth, runner, staging store or evaluator. S9 reviews read-only. Distinguish structural constraints and semantic obligations. Recovery may be impossible when all original evidence is lost; report that explicitly. A verified source commit is permitted in main under development-first; no claim of behavior PASS without live observed journeys. Historical receipts never rewritten. If host cannot execute independent reviews, record NOT_RUN and bounded residual risk.

## S8–S11 — execution receipt

- Main source implementation 6e32b9d5b15979cd42a5e3e19076f884cfe6a110. Native 20/20; six adversarial old/new cases; static checks 10/10; two isolated installer fixtures PASS. Source remediation R01–R05 integrated, independent acceptance remains BLOCKED/NOT_RUN.
- Actual evidence and continuation: [ledger](../../arch-improvement/review-log.md#2026-12-15-review-stabilization-03), [memory](../../arch-improvement/memory.md). No new runtime or CE integration.
