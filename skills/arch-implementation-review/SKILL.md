---
name: arch-implementation-review
description: Use when reviewing, verifying, or finishing code that was planned against an arch-rules architecture baseline.
---

# Arch Rules Implementation Review

## Purpose

Review implementation against the architecture baseline, not just tests. Lead with real violations and distinguish defects from non-applicable rules.

## Use With Superpowers

- Use before `superpowers:verification-before-completion`.
- Use after each meaningful implementation slice when architecture boundaries were touched.
- Use in code-review stance when the user asks for review.

## Catalog consumption

Consume the finalized Architecture Context Map from `arch-context` at its exact baseline version and revision. Load full canonical text for applicable review gates, including affected new boundaries; return to context on scope/stage changes or missing/unresolved rule references. The probes below are review techniques; their example IDs do not activate rules by themselves. Apply archive/reserved/unknown handling via the context skill, preserve explicitly required local obligations, and never claim PASS from a catalog label or successor alone.

## Decision-driven review

Use the context map and the reviewed plan's expected evidence to trace the actual change. Read the applicable canonical bodies for the affected boundary and outcome. Group findings and evidence by real decision/behavior, linking all relevant AP IDs across topics. Consider every applicable requirement whose obligation is affected, including newly discovered boundaries; refresh context on material scope change. The phase view is a navigation aid and does not confer PASS or remove a gate. Record only findings with a meaningful consequence, plus explicit unresolved evidence or applicable deviations. Review-only tasks can derive their own evidence view without inventing a plan.

## Review Method

Use the applicable canonical requirements and their verification criteria as the authority. Review probes guide investigation; they do not supply additional normative requirements, thresholds, or severity. A finding needs a concrete impact, source evidence and applicable rule/contract. Evaluate only relevant surfaces.

### 1. Semantic probes

Address each probe with evidence or a reason it is not applicable to the changed scope:

1. **Dependency traceability:** Follow the consumer's capability contract to its actual use and configured implementation. Does the dependency serve the use case? Is a provider detail leaking into the consumer's vocabulary?
2. **Runtime completeness:** Follow changed paths and their ownership. Are old and new implementations both active for the same responsibility? Is a retained path deliberately separate or a conflicting source of behavior?
3. **Entry-point wiring:** Trace the real entry point and representative path through the affected boundaries. Does the running system use the intended composition?
4. **Implementation completeness:** Compare the intended outcome with the behavior and verification evidence. Does the evidence establish the actual result? Have unrelated size/style considerations distorted the design?

The default catalog has related rules (for example AP-020, AP-074, AP-075 and AP-076). Load their canonical bodies if applicable; the questions remain usable with any selected rules.

### 2. Rule-driven checks

Before evaluating PASS, reconcile the received context map with the governing instruction sources and their declared mandatory policy sections, at the recorded authorized revisions. Verify each relevant mandatory local/workspace rule has a disposition and evidence; a missing source, omitted ID, unresolved applicability or unfulfilled mandatory obligation blocks acceptance and returns to context where required. Review applicable mandatory workspace/project constraints from the finalized context map alongside applicable AP rules. Trace the actual code and active paths against the canonical local criteria. For a local modularity or functional-core policy, inspect the affected module ownership/layout, public imports, dependency direction, effect boundaries and representative independent execution as required by that policy. Classify concrete violations of mandatory constraints as architecture findings with impact and evidence; an unresolved mandatory violation or missing required evidence fails architecture acceptance. Use the existing findings and verification artifacts. This method supplies no universal directory layout or purity requirement.

For each applicable gate, read the canonical requirements and criteria at the pinned revision. Trace the affected behavior and contracts; select the smallest useful existing evidence (code path, contract test, integration outcome, measured I/O, or design artifact as appropriate). For persistence, follow actual driver execution when the selected rules govern atomicity, concurrency, replay or round trips. Report a concrete architecture finding when the evidence demonstrates a violation. Record relevant deviations and not-applicable reasons; refer unresolved applicability or changed scope back to context. Do not manufacture a port, test, layer or artifact merely to satisfy a generic probe.

## Structured return to Arch Loop

When invoked by S4 or S9, return original architecture evidence, rule dispositions, findings and verdict using the [review artifact contract](../arch-review/references/review-artifact.md). Carry caller's immutable scope and identity; do not infer missing rule applicability or acceptance. For S4 return findings and coverage to `arch-review`, which owns the single discovery receipt; for S9 return your own architecture receipt. S9 requires a fresh independent invocation; if unavailable, retain actual evidence and report the gap. A standalone invocation retains its existing readable report contract.

## Output Shape

If reviewing code, report findings first:

```markdown
Semantic Probes
- Dependency Traceability: <verified line numbers or finding>
- Runtime Completeness: <clean / split-brain finding>
- Entry Point Wiring: <verified entrypoint wiring or finding>
- Implementation Completeness: <genuine / hollow finding>

Findings
- [P1] <AP-ID>: <file:line> <problem and impact>

Open questions
- ...

Verification
- ...
```

If finishing implementation, give a short pass/fail summary:

```markdown
Architecture verification
- Passed: AP-... and applicable local/workspace rule IDs, with evidence
- Not applicable: rule IDs and reasons
- Semantic Probes: <evidence-backed PASS / justified N/A per probe>
- Residual risk: ...

VERDICT: PASS | FAIL
```

## Verdict Rules

- **VERDICT: FAIL** if:
  - Any unresolved P0, P1, or P2 architecture finding exists against applicable rules or contracts.
  - Verification evidence is missing, relies purely on vacuous receipt mocks, or is non-deterministic.
- **VERDICT: PASS** only when:
  - Every relevant semantic probe has concrete evidence; irrelevant probes have a justified N/A.
  - All applicable AP rules and mandatory workspace/project constraints pass without open P0, P1, or P2 findings or unresolved mandatory violations.
  - Residual architecture risk is clearly documented and bounded.
  - Only P3 findings (optional maintainability observations, line budget smells) remain triaged.

## Common Mistakes

- Counting test pass as architecture pass ("Pass-Signal Halo Effect").
- Accepting class constructors with injected ports without checking if the ports are actually invoked.
- Ignoring old unmigrated files that remain in the repo to keep old tests green.
- Excusing hollow stubs that return fake IDs as "complete" implementations.
- Reporting generic style preferences without AP impact.
- Marking a rule "not applicable" without saying why.
- Accepting a local shortcut that violates a `critical` AP rule.
