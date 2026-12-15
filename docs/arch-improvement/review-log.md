# Arch Loop review ledger

## 2026-12-15-on-demand-review-01

- Candidate: [564b3ebb8ecb8e81805001d58d2e5c1013d70a35](https://github.com/VanDalkvist/arch-loop/blob/564b3ebb8ecb8e81805001d58d2e5c1013d70a35/README.md); original implementation workflow 4.0.0 at 128bf379f57d7e7e8f8968792f4d9679b2d0374f; post-change source contract 5.0.0.
- Scope and S4–S8 decisions: [plan](../superpowers/plans/2026-12-15-on-demand-review.md), F-01–F-04. All selected source changes integrated; no claim of independent closure.
- Evidence: source contract RED 0/5, GREEN 7/7 (including two additional distribution/reference checks). Native JSON Schema tests 11/11; negative control yielded two failing tests; restored exact candidate 11/11.
- S9 architecture: BLOCKED, partial inline evidence only. [Receipt](reviews/2026-12-15-on-demand-review-01-architecture.json).
- S9 product: NOT_RUN. [Receipt](reviews/2026-12-15-on-demand-review-01-product.json).
- Acceptance: BLOCKED. Independent reviewer dispatch and fresh executable host unavailable; no behavioral PASS.
- Distribution: source consumer routing updated and private plugin 0.7.2 read back (33 skills, two manifests, updated discovery description). Host activation remains unverified.
- S10: persist both terminal source receipts and this ledger entry; verify committed content by readback. No external publication of findings beyond source-owned project records.
- S11: [verified lesson](memory.md#2026-12-15--negative-controls-for-review-receipts). No new workflow or architecture rules proposed.
- Resume: a new explicit review against the published candidate, with actual independent architecture/product evidence; an authorized next improvement cycle may start from S1. No pending S9 invocation is carried forward.

## 2026-12-15-on-demand-review-02

- Mode: explicit review-only of 5.0.0 changes; no repairs authorized. Candidate c415759bfa6e99afa24c918cfa7eac04084bf370; change baseline 128bf379f57d7e7e8f8968792f4d9679b2d0374f; workflow pinned at candidate. Previous round and source plan recovered. Applicable architecture baseline 1.1.1 @ 7071d05cb9c099e42f3923111700401cc0dbfe65, current workspace development/review contract inspected. Full independent applicability assessment not established.
- S9 architecture: FAIL (inline source review, independent invocation NOT_RUN). Product: NOT_RUN. Overall acceptance FAIL on confirmed source defects; no independent PASS. Both circuit receipts describe actual provenance.
- Findings (4 P1, 2 P2):
  - R01 [P1] General review coverage omitted: Explicit review can miss correctness, security, data integrity and error-handling defects. Open; repair requires authorized improvement cycle.
  - R02 [P1] Conflicting verdict authorities: Identical missing evidence may receive different terminal statuses. Open; repair requires authorized improvement cycle.
  - R03 [P1] Incomplete persistence recovery route: A failed S10 followed by lost context can lose receipt identity or require duplicate work. Open; repair requires authorized improvement cycle.
  - R04 [P1] Missing immutable change range: Main-first review can inspect the wrong range; edited review policy can influence its own assessment. Open; repair requires authorized improvement cycle.
  - R05 [P2] Schema accepts contradictory receipt states: Mechanically decidable invalid combinations pass schema validation. Open; repair requires authorized improvement cycle.
  - R06 [P2] Behavioral regression matrix remains unexecuted: No demonstrated agent-level proof of routing, failed write recovery, repeated review or actual learning. Open; repair requires authorized improvement cycle.
- Native schema probe: exact Git blob 38513360fcaaa507acd50ad7dd87b1b946f9cb48 reconstructed byte-for-byte; Python jsonschema Draft202012Validator accepted all six adversarial cases. Four structurally decidable contradictions: FAIL with passed coverage and no findings; product circuit/architecture producer; incomplete S4 NOT_APPLICABLE; complete S4 unknown target with no gaps. Two separate semantic checks: duplicate coverage and product PASS with rule-only coverage. No agent E2E claim.
- CE comparison @ 6ac8fc35e542f97f803031191513d17d99ba4999: ce-code-review modes-and-output separates report-only, review coverage, completion and failures; scope uses explicit base and derived change facts; finish-input persists dispatch context and original returns. Reuse those boundaries, without adding CE runtime or another review circuit. Existing positive changes: explicit ordinary-development exclusion, terminal S10/S11, bounded learning, source-owned structured receipts.
- S10 receipts: [architecture](reviews/2026-12-15-on-demand-review-02-architecture.json), [product](reviews/2026-12-15-on-demand-review-02-product.json). Both receipt blobs, ledger and memory were read back byte-for-byte from main at 1b58ee17a6316694ad348309844efd8617ff8c99. The exact reconstructed receipt blobs b14bb2ce38c3f72d83507784525f19388e447536 and 337aa64bf3236ceeb9b93e6a58e33849ca5adf22 passed native Draft202012Validator (2/2). Persistence/readback PASS; independent acceptance remains FAIL.
- S11: [verified schema-test lesson](memory.md#2026-12-15--adversarial-receipt-combinations). No normative or product changes. Review findings remain open.
- Resume: stop review-only. An explicitly authorized repair enters S1/S5; a fresh review receives new IDs. No pending reviewer invocation.

### AI Psychiatry audit — repair scope for round 02 (2026-12-15)

Objective: audit the previous review and decide the minimum repair scope. This is a source-linked disposition update, not another independent review occurrence or authorization to change skills. Reviewed 5.0.0 candidate c415759 and current evidence head e070537; workspace policy unchanged at 3d96486, rule baseline 1.1.1 @ 7071d05, CE pinned at 6ac8fc3. Applied evidence-floor, scope-laundering, loophole and root-cause checks sequentially; completion is this decision and evidence, not product acceptance.

| Original finding | Audit disposition | Minimum correction / acceptance |
| --- | --- | --- |
| AL-5-R01 P1 | Retain. Required coverage was lost when explicit review bypassed S4. Source defect; no measured escaped real code bug. | S9 architecture/code circuit consumes existing arch-review scope and applicable arch-implementation-review probes. Keep two independent circuits and one receipt per circuit. No third reviewer, duplicate S4 pass or code repairs in S9. |
| AL-5-R02 P1 | Retain. Conflicting verdict instructions are observable. The shared artifact text also conflates per-circuit PASS with aggregate PASS. | One owner for verdict semantics; architecture/product skills link to it. Individual result describes that circuit; orchestrator alone reconciles both results. Distinguish confirmed FAIL, unavailable BLOCKED/NOT_RUN and acceptance. Separate completion, persistence and learning. Preserve strict independent acceptance. |
| AL-5-R03 P1 | Retain narrowed. Retry and original IDs already exist in prose. Missing explicit resume entry, durable locator selection and lost-evidence handling are the actual gaps. No demonstrated runtime write failure. | Recover the same round at S10 using existing host/project authorized artifact storage and actual available bytes. Reuse an identical receipt; conflict or lost source is explicit and terminal if recovery is impossible. A fresh review uses fresh IDs and references the incomplete attempt. No additional database, WAL, queue, retry service or promise of recovery after total loss. Early blocked S0–S8 finalization must record only actually attempted states, without inventing S9 evidence or a repository if target is unknown. |
| AL-5-R04 P1 | Retain for change reviews. Missing base/range requirement regresses old Pre-S10 invariant. Whole-repo review needs only pinned snapshot and scope. Changed review-policy provenance is a risk, not a separately observed exploitation. | For a change review record exact base, candidate, scope/changed paths and exclusions, and inspect actual diff. Use trusted governing instructions to assess candidate policy changes against owner intent; do not silently let changed policy suppress its own review. No automatic comparison to moving main, and no new Git wrapper. |
| AL-5-R05 P2 | Retain, four reproduced structural contradictions. Two additional cases test semantic obligations, not proof the whole workflow admits them. | Align schema with the one canonical status contract; enforce only decidable cross-field constraints. Incomplete S4 needs an actual incomplete result or explicitly revised discovery semantics; COMPLETE needs known snapshot or documented contract for non-Git targets. FAIL needs evidence of failure; circuit/producer relationship must agree. Unique coverage identity and product journey completeness must be checked at the existing boundary. Avoid implementing a second general-purpose validator. |
| AL-5-R06 P2 | Reclassify as OPEN_VERIFICATION, not a demonstrated runtime defect. Preserve immutable original receipt and reason. AP-075 applicability is conditional on changed baseline protocol; AP-076 prohibits overclaiming behavioral proof. | Keep actual agent-level end-to-end acceptance open. Use existing available eval/host surfaces. No new harness or mandatory large benchmark. Observe explicit review with terminal persistence, ordinary development excluding S9, interrupted S10 retry, repeated review and full-cycle follow-up. Prior chat demonstrates one lead-run review and Git readback, not independent/ fresh-host activation or reliability. |

#### Independent reproduction of R05 structural probes

Python jsonschema 4.26.0, Draft202012Validator; retrieved pinned schema through authenticated GitHub and reconstructed it locally. Git blob hash matched exactly: 38513360fcaaa507acd50ad7dd87b1b946f9cb48. Direct raw download unavailable (DNS), but byte-identical reconstruction verified. Native schema check and valid base fixture succeeded. All six mutations were ACCEPTED. Reproduce using tests/test_review_contract.py receipt() as base:
- Set verdict=FAIL with unchanged PASS coverage and no findings.
- Set circuit=product while leaving architecture producer.
- Set stage=S4, circuit=discovery, verdict=NOT_APPLICABLE, completion=INCOMPLETE, gaps=["missing scope"], producer.skill=arch-review, producer.execution=inline.
- Set stage=S4, circuit=discovery, verdict=NOT_APPLICABLE, producer.skill=arch-review, producer.execution=inline; set target.revision and target.snapshot=null, leave COMPLETE and no gaps.
- Duplicate the sole coverage row.
- Set circuit=product and producer.skill=arch-product-review; leave only rule PASS coverage.

The first four expose gaps between declared contract and native schema; the last two are explicit semantic coverage/identity obligations. A valid JSON document is insufficient evidence of independent execution. No new defect count for repeating these six probes. Earlier design audit A02/A03/A05 overlaps the same concerns; do not count design warnings or this audit as separate independent defects.

#### Selected repair boundary

Five source repair directions, one behavioral acceptance condition. Group changes into: S9 review responsibility/scope; common status and schema contract; S10/S11 recovery and checkpoint continuity. Preserve explicit S9, existing 12 skills and two circuits, S10/S11 after terminal outcomes, no automatic product fix, no CE runtime dependency. CE scope (explicit base), modes-and-output (separate coverage/result), and finish-input (recoverable original returns) supply patterns only. Review depth, CE delegates, automatic EO delivery and schema/history migration are parked; no evidence they are required for these repairs. Schema guards and status semantics must be consistent; test actual existing negative cases before claiming repair. The current review-only verdict FAIL stands, and independent acceptance is still unverified. Implementation remains untouched in this audit.
