# Source review artifact

`arch-review` owns this contract and [JSON Schema](review.schema.json), version 3. Workflow release is defined in repository VERSION. S4 has one discovery receipt owned by arch-review. S9 has one architecture/code receipt owned by arch-implementation-review (using arch-review methods) and one product receipt owned by arch-product-review. The orchestrator owns dispatch and aggregate acceptance; arch-review owns finding identity, lifecycle and reconciliation semantics; arch-ledger owns source retrieval, durable receipts, decision history and checkpoint recovery; arch-memory owns learning. Human reports are projections of original evidence. Standalone reviews follow these verdict meanings; the workflow schema applies to S4/S9 receipts.

## Scope and identity

Before dispatch allocate one roundId per attempt, and distinct reviewIds for expected producers. Pin the workflow, architecture baseline and governing policy sources. Set target.scopeKind to change or repository. A change review records exact baseRevision and candidate revision/snapshot, actual changed paths within scope and excludedPaths with reasons in scope/context. Use the recorded starting revision or caller-authorized range, not a moving main comparison; inspect the actual diff and account for unrelated/concurrent work. For a repository review baseRevision is null; record the pinned snapshot and scope/exclusions. If a necessary range or snapshot cannot be resolved, keep missing values null and name the gap. A dirty candidate needs frozen content/diff plus digest and locator. A changed candidate cannot inherit a prior PASS. For changes to review instructions, retain governing authorized policy provenance in context and evaluate candidate instructions against that authority and intent. Candidate text cannot grant itself new authority.

A new review uses new reviewIds; retrying persistence uses the original IDs/bytes. Capture source observations at the reviewer, with sanitized locators and evidence sufficient to recheck. Keep private payloads, transcripts and credentials out of receipts. For early failures before review starts, record attempted-state evidence via arch-ledger, without manufacturing reviewer results.

## Findings and coverage

### Finding identity

- Produce each finding once in the original review. Assign a unique `occurrenceId`; reuse the original `findingId` when a previous finding is demonstrably the same defect, with `priorRefs`. Assign a new stable `findingId` to a new defect. A `new` identity has an empty `priorRefs`; a `linked` identity has at least one valid prior reference; an `unresolved` identity has `findingId=null` and retains candidate prior references where known. Each receipt has unique occurrence IDs and at most one occurrence per stable finding ID. Exact identity matching may be mechanical; semantic equivalence requires evidence. A review occurrence is not an independent recurrence.
- Preserve severity, confirmation and disposition separately. Every finding needs concrete impact and evidence. Unverified suspicion stays unresolved. Deferred P0–P2 remain visible and blocking under the verdict rules. Only mark a prior defect resolved with evidence of closure in the reviewed candidate. Preserve original IDs across repair and review; later verification is a new occurrence.
- Severity expresses observed impact. AP priority expresses the rule's normative strength. Keep both meanings separate.

### One qualified rule identity

Use the same `ruleRef` object for finding attribution and rule coverage:

```json
{
  "namespace": "arch-rules",
  "ruleId": "AP-050",
  "source": "https://github.com/ai-meatbags/arch-rules/blob/<revision>/rules/contracts/AP-050.md",
  "revision": "<exact immutable source revision>"
}
```

- `namespace`: stable logical source namespace, such as `arch-rules`, `projects-home`, or a project-policy namespace.
- `ruleId`: canonical ID within that namespace.
- `source`: exact rule file or section locator.
- `revision`: exact immutable revision containing that rule. A referenced rule always has a non-null revision.
- For the selected baseline namespace, the reference must use the receipt's exact baseline revision and the path recorded for that ID in that revision's `index.json`. Local/workspace rules use their own namespace, source locator and source revision.
- Do not copy rule titles, priority, maturity stage, applicability metadata or normative text into the receipt. The source remains authoritative.

A finding uses `ruleLinks[] = { rule: ruleRef, status, reason }`. Multiple independent obligations may govern one finding. `status=mapped` records an established relationship; `status=disputed` records a grounded candidate whose relationship remains contested. Each link has its own reason.

### Finding attribution states

- `mapped`: one or more rule links; every link has `status=mapped`. A local-only finding uses the actual local/workspace rule namespace and ID. No aggregate `mappingReason` is needed.
- `other`: no rule links. The reviewer/lead inspected the selected baseline and applicable local/workspace sources and found no governing rule. Supply `mappingReason` naming the inspected sources and why none match.
- `disputed`: at least one grounded candidate link has `status=disputed`; established mapped links may coexist. Supply `mappingReason` describing the contested relationship.
- `unresolved`: no rule links because evidence is insufficient to identify a grounded candidate. Supply `mappingReason` describing the missing evidence. If a concrete candidate exists and its applicability is contested, use `disputed`.

Use `other` only after relevant rule sources were inspected. Use `unresolved` when evidence is missing. Never invent AP IDs or turn unresolved attribution into Other to improve statistics. The schema requires the matching link/reason combinations; arch-ledger verifies their source meaning.

### Review Evidence Set and coverage

The finalized Architecture Context Map owns a finite **Review Evidence Set** for the exact review scope. This is the expected coverage denominator. It contains only checks that materially govern the reviewed change or behavior:

- selected AP rules whose applicability and obligations affect the scope;
- applicable mandatory workspace/project policy obligations, recorded with their own stable IDs and sources;
- selected verification checks with stable IDs and expected evidence;
- public journey classes assigned to the product circuit.

The context map records each expected rule as its qualified `ruleRef`, applicability, requirement effect and expected evidence. Non-rule checks have a stable ID, kind and expected evidence. Record unresolved mandatory applicability explicitly; it prevents PASS. The lead freezes the set and circuit assignment before reviewer dispatch. A material scope/applicability change returns to arch-context and refreshes the same map before changing the expected set.

Each receipt contains exactly one coverage row for every expected item assigned to that circuit. An expected check that could not be executed remains present with `BLOCKED` or `NOT_RUN` and an explicit gap. Unassigned or additional checks need a grounded scope/context reason. Semantic identity is `kind + (namespace, ruleId)` for rule rows and `kind + id` for other rows; journey identity also includes its `journeyClass`. Duplicate identities remain invalid even when their JSON objects differ. Reject duplicate `occurrenceId` and duplicate `findingId` within one receipt, duplicate rule links by `namespace + ruleId`, duplicate rule coverage by qualified rule identity, and duplicate non-rule coverage by stable ID. For product PASS, reject repeated `journeyClass` values even when journey IDs differ.

Coverage records observed outcomes:

```json
{
  "kind": "rule",
  "rule": {
    "namespace": "arch-rules",
    "ruleId": "AP-050",
    "source": "https://github.com/ai-meatbags/arch-rules/blob/<revision>/rules/contracts/AP-050.md",
    "revision": "<exact immutable source revision>"
  },
  "requirement": "blocking",
  "applicability": "applicable",
  "outcome": "PASS",
  "reason": "The canonical status contract and its transition criteria were checked.",
  "evidence": [
    { "locator": "src/status.ts", "observation": "The canonical status set and allowed transitions are enforced." }
  ]
}
```

- Rule rows use the shared `ruleRef`; they do not carry a second free-form AP `id`.
- Verification rows use `kind=verification`, a stable `id`, source, applicability, outcome, reason and evidence.
- Journey rows use `kind=journey`, stable `id`, `journeyClass`, public source, applicability, outcome, reason and evidence.
- The architecture circuit records rule and verification checks. The product circuit records public journeys only. S4 discovery may record rule and verification checks. JSON Schema enforces these circuit-specific shapes.
- The product reviewer receives sanitized public symptoms and intended outcomes. It stays black-box, does not inspect implementation or independently resolve AP applicability, and uses only caller-supplied rule references. When the caller supplies no grounded reference, use `ruleMapping=unresolved` with a `mappingReason`; never infer an AP from the visible symptom alone.
- The Review Evidence Set is scope-selected. Inspecting metadata for all active APs is part of context discovery; receipt coverage remains limited to the rules and obligations selected for this review. Do not generate a catalog-wide AP matrix or require every guideline on every review.

Schema examples cover `example-pass`, `example-fail`, `example-other`, `example-disputed`, `example-incomplete` and `example-repeat`; the native contract suite validates every embedded example.

### Requirement effect and assessment outcome

Keep normative obligation separate from the observed outcome:

- `requirement=blocking`: a failed applicable criterion prevents PASS under the canonical priority, project stage, applicability, approved deviation and local mandatory policy.
- `requirement=advisory`: a recommendation is materially assessed and recorded; its failure remains visible and does not alone prevent PASS.
- `requirement=unknown`: the obligation effect is unresolved. The row must be BLOCKED/NOT_RUN and the circuit cannot PASS.

`applicability`, `requirement` and `outcome` are independent axes: applicability says whether the rule governs this scope; requirement says how strongly an applicable obligation binds; outcome records what the evidence showed. The canonical priority and stage may establish a blocking/advisory requirement while applicability remains unknown. Either unknown applicability or unknown requirement effect requires `BLOCKED`/`NOT_RUN`; `not_applicable` requires outcome `NOT_APPLICABLE`. A row-level `NOT_APPLICABLE` requires a concrete reason and evidence. A failed advisory assessment may coexist with a PASS verdict when every blocking obligation and required verification passes. An advisory failure alone cannot establish FAIL.

## Prior-finding reconciliation

Before S9 dispatch, recover the relevant prior rounds, original findings and recorded decisions through arch-ledger, including S4 discovery and selected repairs for the current cycle. Use the existing ledger and immutable receipts; no separate registry. Identify previously open/blocked or not yet verified findings that affect this scope, even when the immediately preceding receipt omitted them. Retain the original references and known severity/confirmation. Required rechecks include in-scope open or unverified P0–P2, selected repairs and mandatory obligations; other open observations still remain visible and may be explicitly deferred. Use the actual occurrence locator if stable identity was unresolved. Freeze the expected prior-finding references and circuit assignment in the existing round context before examining results; include a history gap if required evidence is missing. A genuinely new review with no known prior findings records that fact; inaccessible history is not proof of an empty backlog.

Reconcile each expected reference against the current candidate before aggregate acceptance:

- For an actually rechecked defect with established identity, produce a linked occurrence with the original findingId, priorRefs and fresh evidence. If identity is still uncertain, retain the original occurrence reference and unresolved identity; do not invent a stable ID. A newly established identity requires evidence of the relationship. Preserve the original finding and explain any evidence-backed change in confirmation, severity or disposition. A verified resolution requires evidence that the actual defect is gone at the reviewed candidate, including independent verification where required. A refuted prior finding needs discriminating evidence and a rejected confirmation; it is not counted as a repaired defect.
- A defect that remains confirmed and open keeps its original identity and is evaluated under the existing verdict rules. Source remediation or a passed isolated check alone does not establish independent closure. Do not mark a known prior blocker resolved simply because it is absent from current findings or no reviewer rediscovered it.
- When a required prior finding was not rechecked, retain its original reference as open pending evidence, with an explicit unassessed coverage/gap reason in the current round. Use available actual coverage rows; do not manufacture a reviewer occurrence, downgrade historical severity/confirmation or claim a new failure without fresh evidence. Missing required closure evidence prevents full PASS. An unrechecked optional P3 remains open but does not independently block PASS. When a prior finding is demonstrably outside the frozen scope, record the exclusion and reason; it remains open in history and cannot be represented as closed. A slice verdict is limited to that slice.
- When receipts overlap, reconcile same-defect observations by evidence and stable references; preserve original bytes and record the linkage in the existing ledger rather than rewriting a receipt. Uncertain equivalence stays unresolved. Count distinct defects only when identity is established; report unresolved identity separately from verified distinct counts. Cross-circuit assignment must cover all expected in-scope findings, without exposing implementation internals to the product reviewer; pass sanitized public symptoms and intended outcomes only.

The lead applies this method once to the frozen expected set and actual returns, records the prior reference and linked current occurrence or unassessed/excluded reason in the existing round ledger, and checks for missing expected items. This semantic reconciliation is part of S9, not a third reviewer or a new artifact. Do not recursively review the review itself. Use S10 to persist actual evidence and the decision trace; a persistence retry reuses it unchanged. The next fresh review re-evaluates relevant open references with fresh evidence.

## Verdict authority

Completion describes the assessed scope; verdict describes its result.

- `COMPLETE` means every item in the frozen Review Evidence Set assigned to this circuit was assessed, there are no unresolved/unexecuted expected checks, at least one real PASS/FAIL assessment exists, and `gaps=[]`.
- `INCOMPLETE` requires at least one explicit gap. Preserve all findings and actual evidence already observed.
- `FAIL`: a confirmed open P0–P2 finding, or an actually failed blocking check. A failed advisory rule alone does not establish FAIL.
- `BLOCKED`: a required prerequisite, independent dispatch, evidence, applicability or requirement effect is unresolved, with no confirmed blocking failure established. Inline review may preserve partial evidence but cannot PASS.
- `NOT_RUN`: no reviewer execution. Use `execution=not_run`, null producer identity, no findings and no invented executed checks. Any retained expected coverage rows are `BLOCKED` or `NOT_RUN`; a non-executed reviewer cannot assert `NOT_APPLICABLE`.
- `PASS`: the circuit independently executed at the frozen candidate with COMPLETE coverage, no failed blocking check, no failed required journey/verification, no open confirmed or unresolved P0–P2 finding, and no unresolved mandatory obligation. Assessed advisory failures remain in coverage and may coexist with PASS.
- Top-level `NOT_APPLICABLE` is reserved for S4 discovery when discovery completed; it carries no acceptance claim. S9 architecture/product receipts use row-level `NOT_APPLICABLE` only for evidenced non-applicability and retain a circuit verdict of `PASS`, `FAIL`, `BLOCKED` or `NOT_RUN`. A product PASS still requires at least one actual journey PASS.
- Product PASS requires exactly three journey rows, one each for `happy_path`, `empty_state`, and `error_recovery`. Each class needs an actual PASS or evidence-backed NOT_APPLICABLE result; at least one journey must PASS. The schema enforces three rows and the presence of all three classes; arch-ledger also rejects duplicate journey classes. The product reviewer remains black-box and exercises only public behavior.
- Each circuit reports its own result independently. The architecture circuit owns code, rule and technical verification; the product circuit owns public user journeys.

The orchestrator alone reconciles provisional acceptance at S9 and final acceptance after S10 validation/readback. Any confirmed blocking failure gives FAIL; otherwise missing required evidence, invalid receipts or failed persistence prevents PASS. Overall PASS requires both independent circuit PASS receipts for the same scope/candidate, distinct actual reviewer identities, applicable mandatory verification, verified durable receipts, and complete prior-finding reconciliation with no unresolved applicable blocking obligation. Record completion, acceptance, validation, persistence and learning separately. A deliberately excluded circuit is NOT_RUN with a scope reason; a narrower review does not establish full acceptance. The human report preserves those distinctions.

## Validation boundary

Run the source-owned Node.js/TypeScript receipt structure sensor (`npm run validate:receipt -- <receipt.json>` from an installed Arch Loop repository checkout). It uses Ajv 8's native Draft 2020-12 implementation and the exact `review.schema.json` at that workflow revision. Exit 0 means structural validity only; exit 1 means invalid data; exit 2 means invocation/input/schema failure. A skill-only host without the checkout/dependency records NOT_VERIFIED, or uses an available trusted native Draft 2020-12 validator in its existing JS/TS environment. Do not silently substitute another language or claim acceptance from a structural result. Then arch-ledger performs these semantic checks using the source revisions and context already recovered for the review:

1. **Baseline integrity:** resolve `VERSION`, `catalog.json`, `index.json` and rule bodies at one exact baseline revision. Verify their version agreement, issued ID range, reserved records, unique identities and indexed source paths.
2. **Qualified references:** resolve every `ruleRef` at its declared source revision. For refs in the selected baseline namespace, require the exact top-level baseline revision and the canonical `index.json` path. Reject unknown/reserved IDs and archived IDs used as active rules. An explicitly historical archived reference retains its archived status/reason and is never auto-substituted with a successor. For local/workspace namespaces, verify the stable rule ID or heading anchor in the exact source revision.
3. **Expected coverage:** compare the receipt against the frozen Review Evidence Set in `contextRef`. Require exactly one row per assigned expected item, no missing expected rows, no duplicate semantic identities and no ungrounded extras. Do not infer an empty expected set from an empty receipt; read the context map. Do not require a catalog-wide AP matrix.
4. **Cross-reference consistency:** finding links and rule coverage use the same qualified `ruleRef`. Reject duplicate `namespace + ruleId` links even when reasons differ; duplicate occurrence/finding IDs within one receipt; and duplicate semantic coverage identities. Baseline refs must agree with the receipt baseline; local refs must agree with their own source revisions.
5. **Attribution semantics:** `mapped` has only established links; `other` records completed source inspection with no match; `disputed` has at least one grounded disputed candidate; `unresolved` records insufficient evidence and has no candidate links. Check the required mapping rationale and local-only namespaces.
6. **Obligation semantics:** derive `blocking`/ `advisory` from canonical priority, maturity stage, applicability, approved deviations and local mandatory policy. Unknown applicability or requirement effect blocks PASS. An advisory FAIL remains observable and non-blocking by itself.
7. **Circuit and round integrity:** verify circuit-specific coverage shape, exactly three product journey rows with one of each class for product PASS, NOT_RUN coverage semantics, same round/workflow/baseline/candidate/scope across both S9 receipts, distinct independent reviewer identities, valid prior references and frozen prior-finding reconciliation.
8. **Persistence:** read back the exact original receipt bytes from the authorized ledger location. A successful write call alone does not establish persistence.

JSON Schema establishes structure and local field combinations. It cannot establish membership in a dynamically selected catalog, equality with an external revision, expected-set completeness, semantic duplicate identity, or actual evidence truth; those checks belong to the existing arch-ledger boundary. Do not add a second general-purpose validator or new runtime for these checks.

If native validation or required source evidence is unavailable, preserve the provisional receipt and report `NOT_VERIFIED`/the specific gap. Never convert an unverified receipt into PASS. Historical v1/v2 receipts remain immutable and refer to their pinned original schema; new receipts use v3. No active legacy decoder is introduced.

Use [arch-ledger](../../arch-ledger/SKILL.md) for persistence, recovery, idempotency and readback. Preserve historical receipts with their pinned original schema. Do not publish private evidence or introduce new effects without project authority.

