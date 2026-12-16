# Arch Loop data flow, guides and sensors

Workflow 7.0.2, receipt schema v3. This describes the current agent protocol and separates implemented source mechanisms from execution evidence.

## State pipeline and data contracts

| State | Inputs | Transformation / owner | Output artifact |
| --- | --- | --- | --- |
| S0 Bootstrap | user intent, repository, authority, Git state | arch-loop + project instructions | target/mode/authority checkpoint |
| S1 Memory | project memory, original receipts, prior checkpoint | arch-memory | relevant lessons or none |
| S2 Orientation | target, pinned baseline, workspace/project policies, lessons | arch-orientation + arch-context | Architecture Context Map and finite Review Evidence Set |
| S3 Intent/research | context, user goal, reference evidence | relevant research / arch-context | settled intent, finalized map |
| S3a Legacy | scoped candidate | arch-legacy-discovery | bounded candidate packet or skip |
| S4 Discovery | frozen scope, context, candidate | arch-review + architecture methods | discovery receipt JSON (schema v3) |
| S5 Triage | original findings, intent, authority | arch-review + arch-scope-filter; arch-ledger persists S4 | decisions and Scope Decision |
| S6 Plan | READY decision, evidence, selected fixes | arch-slice-planning + planning skill | saved Markdown plan with slices and acceptance checks |
| S7 Plan review | saved plan and context | planning review | reviewed plan or required changes |
| S8 Fix | reviewed slice, candidate | arch-fix, native checks | changed candidate, red/green or inspection evidence |
| S9 Verify | candidate, frozen evidence set and prior finding refs | independent architecture/code and product reviewers | two source receipts JSON, reconciliation and provisional verdict |
| S10 Persist | original receipts, context, decisions | arch-ledger, structural sensor and semantic review | immutable receipt files, ledger checkpoint, final acceptance or explicit gap |
| S11 Learn | verified evidence and outcomes | arch-memory; ledger checkpoint update | memory update or explicit learning outcome |
| S12 Stop | checkpoint | orchestrator | user summary and next authorized route |

Review-only: S0 → S1 → S2 → S9 → S10 → S11 → S12. Early blocked attempts retain actual evidence; no invented receipts. S10 retry preserves original bytes and IDs. Full-cycle continuation returns to the appropriate existing state. The map, triage and plan review may be retained in existing plan/ledger/host artifacts; they do not have a separate JSON contract today. A frozen map must remain recoverable for validation. Repeated prose tokens do not measure guide adherence; behavioral verification requires actual agent execution.

## Data ownership and persistence

- Arch Rules and project policies own canonical rule text, identity, priority and stage. Context selects relevant obligations and expected evidence, without copying the entire catalog into receipts.
- S4/S9 receipt JSON: target, workflow/baseline revision, contextRef, producer, coverage, findings, verdict, gaps. Shared qualified ruleRef joins coverage and finding links. Review identity, finding identity and occurrence identity are distinct.
- Ledger: decisions, source refs, prior-finding reconciliation, completion and persistence evidence. Markdown; no separate structured lifecycle registry.
- Memory: distilled lessons; Markdown. S11 may return NO_CHANGE. Changes to normative guides go through their owner/Knowledge Loop, with verified evidence and authority.
- Downstream Engineering Observations integration is source-owned and follows the current authorized publication protocol; this portable pack neither exports nor implements its consumer. Ouroboros owns research on intervention effects.

## Guides, sensors, gates

Interpretation of Birgitta Böckeler's [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) (2026-04-02) and Martin Fowler's [Refactoring Module Dependencies](https://martinfowler.com/articles/refactoring-dependencies.html) (2015-10-13).

| Role | Actual mechanism | Evidence boundary |
| --- | --- | --- |
| Inferential feedforward (guide) | AGENTS, Arch Rules, context map, skills, reviewed plan, memory | Guides are inputs to reasoning; reading is not adherence. |
| Computational feedforward | JSON Schema descriptions and valid examples constrain the output contract; native tool affordances when available | JSON Schema is a declarative contract; examples guide authors. It does not itself generate or enforce an agent output. |
| Computational feedback (sensor) | Native tests, lint/build/checks supplied by the target; Ajv structural sensor in this repo | Specific executed result on a candidate. The TS sensor has source code; execution needs a Node checkout with Ajv. |
| Inferential feedback (sensor) | S4/S9 architecture/code review, product intent assessment, semantic attribution | Requires actual evidence, scope, provenance; inference is fallible. |
| Behavioral feedback | Product black-box real journeys, native e2e | Only actual interactions count; unavailable execution remains NOT_RUN. |
| Gate | S5 scope, S7 plan, S9 provisional/S10 final acceptance | Policy decision consumes sensor results. It is not a measurement. |
| Observation/history | immutable receipt, ledger and evidence | Carries measurement and provenance; receipt creation alone is not a sensor. |
| Adaptation | S11 Knowledge Loop, source-owned improvement of guides/sensors | Reuse lessons, verify effects; no forced growth of instructions. |

The structural sensor exposes a narrow API with explicit inputs; composition supplies filesystem and process effects. The semantic validation sequence in the artifact contract remains agent-executed: external catalog membership, expected-set matching, cross-receipt identity and evidence truth are not guaranteed by Ajv. The current context/decision history is partly Markdown; deterministic cross-artifact checking needs a stable structured expected-set input first. Do not duplicate semantic policy, introduce a registry or claim complete automation. Keep inexpensive native feedback close to S8, use S9 for independent evidence, then S11 to improve the guides or sensors where justified.


## Control flow and data flow

Solid edges describe control/data handoffs in the skill protocol. Dotted edges describe learning or optional downstream consumption. The state machine is agent-executed; the diagram does not imply a deployed workflow engine.

```mermaid
flowchart TD
    G["Guides: pinned rules, project policy, skills"]
    M["Memory and prior ledger/receipts"]
    U["User intent and authority"]
    A["S0-S2: context recovery and orientation"]
    C["Architecture Context Map + Review Evidence Set"]
    R["S3-S3a: research and bounded legacy discovery"]
    D["S4: discovery review"]
    F["Discovery receipt JSON"]
    T["S5: triage / scope gate"]
    P["S6-S7: saved, reviewed plan"]
    X["S8: execute bounded slice"]
    N["Native tests / lint / build receipts"]
    V["S9: freeze candidate, scope, prior IDs"]
    AR["Architecture/code reviewer"]
    PR["Product reviewer"]
    RA["Architecture receipt JSON"]
    RP["Product receipt JSON"]
    S["Structural sensor: Ajv"]
    H["Semantic reconciliation and acceptance decision"]
    L["S10: original receipts + ledger/checkpoint"]
    K["S11: learning outcome"]
    Z["S12: summary / stop"]
    EO["Engineering Observations: validated consumer draft"]
    O["Ouroboros: intervention research"]

    G --> A
    M --> A
    U --> A
    A --> C
    C -->|Full cycle| R
    R --> D
    D --> F
    F --> T
    T -->|READY| P
    P --> X
    X --> N
    N --> V
    C -->|Explicit review| V
    C --> V
    V --> AR
    V --> PR
    AR --> RA
    PR --> RP
    RA --> S
    RP --> S
    S --> H
    C --> H
    M --> H
    H --> L
    T -->|No selected fixes or blocked| L
    L --> K
    K --> Z
    K -.->|Authorized next round| A
    K -.->|Verified lesson / owner-authorized change| G
    L -.->|Separate admitted consumer| EO
    EO -.-> O
    O -.->|Tested improvement hypothesis| K
```

S4 receipt validation and persistence also occur at S5 before repair; both use the same schema and ledger boundary. Every early terminal failure goes through S10/S11 with the evidence actually available. Reconciliation may be provisional at S9; final acceptance includes S10 validation and readback. Resume at S10 uses original bytes and identities.

### Artifact inventory and concrete example

The current protocol deliberately uses existing files and references. Formats below describe what is actually specified today.

| Artifact / payload | Format and owner | Durability / current limit |
| --- | --- | --- |
| Rule catalog and policy | JSON metadata + Markdown bodies, baseline/project owners | Git-pinned canonical inputs |
| Context Map / Review Evidence Set | Structured concepts in Markdown or existing host/plan context, arch-context | No separate versioned JSON schema or deterministic set-equality checker |
| Legacy candidates, research and scope decision | Existing packet/plan/ledger/host output, relevant skills | No universal persisted JSON receipt |
| Reviewed slices | Markdown Superpowers plan, arch-slice-planning | Saved plan, target and acceptance criteria |
| Changed candidate and native evidence | Git revision or frozen dirty snapshot; actual tool outputs, arch-fix/target project | No universal tool-output envelope or raw-log store |
| Review receipts | JSON Schema v3, arch-review and circuit producers | S4/S9 original source records at existing ledger owner |
| Structural validation result | JSON `{ kind: "receipt-structure", valid, errors }`, TS CLI | Command output; no separate mandatory durable file |
| Acceptance, triage, finding continuity and checkpoint | Markdown ledger, arch-ledger/orchestrator | Original source IDs/refs, decisions, validation/readback status |
| Learning outcome | Existing memory.md and checkpoint, arch-memory | Verified reusable lessons or NO_CHANGE / explicit gap |
| EO consumer record | EO-owned Zod contract | Separate extraction, semantic admission and delivery; no active v3 automatic export in Arch Loop |

A real source example is [round 07](arch-improvement/review-log.md#2026-12-16-review-receipt-v3-07), targeting 7.0.0 candidate `61e75f0855a44adca5aeea0f4622736df2fc207a`, before the TypeScript migration:

- [Frozen context and expected set](https://github.com/VanDalkvist/arch-loop/blob/61e75f0855a44adca5aeea0f4622736df2fc207a/docs/superpowers/plans/2026-12-16-review-receipt-v3.md#frozen-architecture-context-map-and-review-evidence-set): plan Markdown, 11 AP checks, 4 local obligations, 4 verification checks, 3 product journeys.
- [Architecture JSON](arch-improvement/reviews/2026-12-16-review-receipt-v3-07-architecture.json): 19 expected rows, all NOT_RUN; zero findings, incomplete execution.
- [Product JSON](arch-improvement/reviews/2026-12-16-review-receipt-v3-07-product.json): 3 journey rows, all NOT_RUN; zero findings, incomplete execution.
- [Ledger](arch-improvement/review-log.md#2026-12-16-review-receipt-v3-07) and [memory](arch-improvement/memory.md#2026-12-16--receipt-v3-cross-field-guards-and-verification-boundaries): persisted with exact Git readback; native full-schema validation and independent acceptance remained open.
- Empty findings in these receipts provide no measured defect-free outcome. Round 06 contains actual prior findings under its historical schema v2; preserve those originals. A future v3 repeat uses the same stable finding IDs when evidence supports the match.

## Where the harness is strong and where evidence is missing

Böckeler distinguishes feedforward and feedback, computational and inferential execution, and maintainability, architecture fitness and behavior. Apply those axes to each control separately:

| Regulation goal | Feedforward | Feedback | Actual boundary |
| --- | --- | --- | --- |
| Maintainability | MOD-001, stack policy, selected AP, narrow skills | target-native lint, tests, structural checks; S4/S9 code review | Native checks depend on actual target tooling; no universal automatic instrumentation |
| Architecture fitness | pinned rule criteria, map, reviewed slices | S9 architecture/code inference; Ajv for the receipt format | Ajv checks the shape of the measurement, not whether architecture satisfies AP rules |
| Product behavior | user job, acceptance criteria, public journey definitions | public commands/UI/API and independent product assessment | Actual journeys require an authorized executable host; NOT_RUN remains unknown |
| Review-process integrity | stage/circuit contract, IDs, schema and authoring instructions | structural sensor, semantic ledger reconciliation, prior-finding checks | Cross-artifact semantic checks are still agent-executed |
| Harness learning | previous memory, explicit owner corrections | recorded failures and rechecks, external EO/Ouroboros research | Control exposure and reduced recurrence require measured independent tasks |

A schema is a guide when supplied as a constrained authoring contract, and becomes computational feedback when a validator runs on returned data. No provider-native constrained generation is established by these files. Gates consume evidence and make a decision; receipts carry observations. S11 is the steering loop: select a justified change to a guide or sensor, preserve source ownership, and measure its effect later.

Fowler's configuration/use separation supports the current sensor: `createReceiptValidator(schema)` receives the contract explicitly; the composition module reads the filesystem and invokes the validator. It returns Ajv diagnostics with no extra registry or runtime dependency on ledger/EO. Node type stripping is execution support, not a type checker ([Node documentation](https://nodejs.org/api/typescript.html)); the current manifest has no `tsc` gate. The production boundary accepts unknown JSON and checks it at runtime, while intentionally malformed test fixtures have localized mutable types. Strict compile-time verification and native behavioral execution remain separate evidence.

The most useful next deterministic improvement is conditional on a real missing/incorrect cross-artifact comparison: give the existing expected set a stable machine-readable representation, then compare qualified keys, pinned rule references and candidate identity with the original receipts. Keep it at the existing context/ledger boundary. Until such a slice is implemented and tested, the current semantic checks remain manual/inferential. Avoid a new rule engine, universal sensor registry or obligatory standalone file for each state.

## Current toolchain

Node.js >=22.18 with native type stripping and test runner; Ajv 8 Draft 2020-12. `npm install`, `npm test`, `npm run validate:receipt -- <receipt.json>` in the checkout. The sensor is structural only and does not mutate input. Exit 0 valid structure, 1 invalid, 2 invocation/input/schema failure. No production service or new workflow state.
