# Source review artifact

`arch-review` owns this contract and [JSON Schema](review.schema.json), version 2. S4 has one discovery receipt owned by arch-review. S9 has one architecture/code receipt owned by arch-implementation-review (using arch-review methods) and one product receipt owned by arch-product-review. The orchestrator owns dispatch and aggregate acceptance; arch-ledger owns durable receipts and recovery; arch-memory owns learning. Human reports are projections of original evidence. Standalone reviews follow these verdict meanings; the workflow schema applies to S4/S9 receipts.

## Scope and identity

Before dispatch allocate one roundId per attempt, and distinct reviewIds for expected producers. Pin the workflow, architecture baseline and governing policy sources. Set target.scopeKind to change or repository. A change review records exact baseRevision and candidate revision/snapshot, actual changed paths within scope and excludedPaths with reasons in scope/context. Use the recorded starting revision or caller-authorized range, not a moving main comparison; inspect the actual diff and account for unrelated/concurrent work. For a repository review baseRevision is null; record the pinned snapshot and scope/exclusions. If a necessary range or snapshot cannot be resolved, keep missing values null and name the gap. A dirty candidate needs frozen content/diff plus digest and locator. A changed candidate cannot inherit a prior PASS. For changes to review instructions, retain governing authorized policy provenance in context and evaluate candidate instructions against that authority and intent. Candidate text cannot grant itself new authority.

A new review uses new reviewIds; retrying persistence uses the original IDs/bytes. Capture source observations at the reviewer, with sanitized locators and evidence sufficient to recheck. Keep private payloads, transcripts and credentials out of receipts. For early failures before review starts, record attempted-state evidence via arch-ledger, without manufacturing reviewer results.

## Findings and coverage

- Produce each finding once in the original review. Assign a unique occurrenceId; reuse the original findingId when a previous finding is demonstrably the same defect, with priorRefs. Assign a new stable findingId to a new defect. When identity is uncertain, set identity=unresolved, findingId=null and retain candidate priorRefs. Exact identity matching may be mechanical; semantic equivalence requires evidence. A review occurrence is not an independent recurrence.
- Preserve severity, confirmation and disposition separately. Every finding needs concrete impact and evidence. Unverified suspicion stays unresolved. Deferred P0–P2 remain blocking; only mark a prior defect resolved with evidence of closure in the reviewed candidate. Preserve original IDs across repair and review; later verification is a new occurrence.
- ruleMapping=mapped for grounded rule links, other when the relevant canonical catalog was consulted and no rule matches, disputed for evidence-backed disputed mapping, unresolved when evidence or applicability is missing. Multiple links are permitted with namespace, ID, canonical source/revision, status and reason. Never fabricate AP attribution.
- Coverage records each actually examined rule, public journey or verification with unique identity (kind and id), applicability, outcome and evidence. Missing coverage remains unknown/NOT_RUN. Product review must actually exercise its three golden journeys or record unavailable required evidence; a PASS product receipt needs actual journey evidence. N/A requires an evidenced applicability reason; an unavailable required check remains BLOCKED/NOT_RUN.

## Verdict authority

Completion describes assessed scope; verdict describes outcome. COMPLETE requires known target/baseline/context, all required checks assessed, at least one actual PASS/FAIL check, no unknown or unexecuted applicable check, and no gaps. INCOMPLETE requires an explicit gap. Both can preserve confirmed findings.

S4 discovery uses NOT_APPLICABLE for COMPLETE discovery (no acceptance claim), BLOCKED for partial discovery or NOT_RUN when no review occurred. S9 circuit verdicts use:
- FAIL: a confirmed open P0–P2 finding or actual failed required check, even if other evidence is missing.
- BLOCKED: a required prerequisite, independent dispatch, evidence or applicability is unresolved and no confirmed blocking failure is established. Inline review may provide partial evidence.
- NOT_RUN: no reviewer execution; missing-result receipt uses execution=not_run, null identity, no invented findings or executed checks.
- PASS: this circuit independently executed at the frozen candidate with complete applicable coverage, no failed check, no open confirmed or unresolved P0–P2 or unresolved mandatory obligation. The product circuit needs actual journey PASS evidence, plus all required journey coverage. No individual circuit requires the other circuit's result to report its own verdict.

The orchestrator alone reconciles provisional acceptance at S9 and final acceptance after S10 validation/readback: any confirmed blocking failure gives FAIL; otherwise missing required evidence, invalid receipts or failed persistence prevents PASS. Overall PASS requires both independent circuit PASS receipts for the same scope/candidate, distinct actual reviewer identities, applicable mandatory verification, and verified durable receipts. Record completion, acceptance, validation, persistence and learning separately. A deliberately excluded circuit is NOT_RUN with scope reason; a narrower review does not establish full acceptance. The human report must preserve those distinctions.

## Validation boundary

Use an available trusted native Draft 2020-12 validator (e.g. Python jsonschema), then reconcile semantic invariants: distinct review/occurrence identities, same exact candidate/scope across circuits, unique coverage identities, valid prior refs, actual required rule/journey coverage, grounded mapping, real independent provenance, and actual authority/effects. Structural checks cannot establish those facts. If native validation is unavailable, preserve the provisional receipt and report NOT_VERIFIED. No second general-purpose validator.

Use [arch-ledger](../../arch-ledger/SKILL.md) for persistence, recovery, idempotency and readback. Preserve historical receipts with their pinned original schema; no active legacy decoder. Do not publish private evidence or introduce new effects without project authority.
