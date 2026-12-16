import assert from "node:assert/strict";
import { test } from "node:test";
import { readFileSync } from "node:fs";
import { createReceiptValidator } from "../modules/receipt-validation/index.ts";

const read = (path: string) => readFileSync(new URL("../" + path, import.meta.url), "utf8");
const schema = JSON.parse(read("skills/arch-review/references/review.schema.json"));
const validate = createReceiptValidator(schema);
const valid = (value: unknown) => {
  const result = validate(value);
  assert.equal(result.valid, true, JSON.stringify(result.errors));
};
const invalid = (value: unknown) => assert.equal(validate(value).valid, false);
const evidence = { locator: "fixture:source", observation: "Observed result." };
const rule = (ruleId = "AP-011") => ({
  namespace: "arch-rules", ruleId, source: "fixture:" + ruleId + ".md",
  revision: "fixture-rules-1",
});
const local = { namespace: "projects-home", ruleId: "MOD-001",
  source: "fixture:architecture.md#MOD-001", revision: "fixture-workspace-1" };
const ruleCheck = (ref = rule(), requirement = "blocking", outcome = "PASS", applicability = "applicable") =>
  ({ kind: "rule", rule: ref, requirement, applicability, outcome,
    reason: "Canonical criterion assessed.", evidence: [evidence] });
const verification = () => ({ kind: "verification", id: "source-contract",
  applicability: "applicable", outcome: "PASS", source: "fixture:tests",
  reason: "Contract checked.", evidence: [evidence] });
const journey = (journeyClass: string) => ({ kind: "journey", id: journeyClass,
  journeyClass, applicability: "applicable", outcome: "PASS", source: "fixture:public-surface",
  reason: "Public journey exercised.", evidence: [evidence] });
const link = (ref = rule(), status = "mapped") => ({ rule: ref, status, reason: "Grounded relationship." });
const finding = (mapping = "mapped", links = mapping === "mapped" ? [link()] : [], reason?: string) =>
  ({ occurrenceId: "occ-1", findingId: "f-1", identity: "new", priorRefs: [],
    title: "Observed contract defect", severity: "P3", confirmation: "confirmed",
    impact: "Bounded impact.", evidence: [evidence], ruleMapping: mapping,
    ruleLinks: links, disposition: "log-only", ...(reason === undefined ? {} : { mappingReason: reason }) });
const receipt = () => ({
  schemaVersion: 3, reviewId: "r-architecture", roundId: "r", stage: "S9", circuit: "architecture",
  target: { repository: "example", revision: "fixture-head", snapshot: "fixture-head",
    scope: "public command", paths: ["README.md"], scopeKind: "change",
    baseRevision: "fixture-base", excludedPaths: [] },
  workflowRevision: "fixture-workflow-7",
  baseline: { namespace: "arch-rules", version: "1.1.1", revision: "fixture-rules-1" },
  contextRef: "fixture:context", planRef: null,
  producer: { skill: "arch-implementation-review", execution: "independent", identity: "reviewer-a" },
  completion: "COMPLETE", verdict: "PASS", coverage: [ruleCheck(), verification()],
  findings: [], gaps: [], residualRisk: [],
});
// Mutable JSON fixtures intentionally support invalid shapes. Production API accepts unknown.
const mutate = (fn: (value: any) => void, expected = false, initial: any = receipt()) => {
  fn(initial); (expected ? valid : invalid)(initial);
};
const product = () => ({ ...receipt(), circuit: "product",
  producer: { skill: "arch-product-review", execution: "independent", identity: "reviewer-b" },
  coverage: ["happy_path", "empty_state", "error_recovery"].map(journey) });
const incomplete = (r: any, verdict = "BLOCKED") => Object.assign(r,
  { completion: "INCOMPLETE", verdict, gaps: ["Evidence unavailable."] });
const discovery = (r: any) => Object.assign(r, { stage: "S4", circuit: "discovery",
  verdict: "NOT_APPLICABLE", producer: { skill: "arch-review", execution: "inline", identity: "lead" } });
const notRun = (r: any) => {
  incomplete(r, "NOT_RUN"); r.producer = { skill: "arch-product-review", execution: "not_run", identity: null };
  r.circuit = "product"; r.coverage = []; r.findings = [];
};

test("complete zero findings", () => valid(receipt()));
test("discovery can record findings", () => mutate(r => { discovery(r); r.findings = [finding()]; }, true));
test("failed review preserves original finding", () => {
  mutate(r => { r.verdict = "FAIL"; r.findings = [finding()]; r.coverage[0].outcome = "FAIL"; }, true);
  mutate(r => { r.findings = [finding()]; r.coverage[0].outcome = "FAIL"; });
});
test("incomplete failure requires gap", () => {
  mutate(r => { incomplete(r, "FAIL"); r.findings = [finding()]; r.coverage[0].outcome = "FAIL"; }, true);
  mutate(r => { incomplete(r, "FAIL"); r.coverage[0].outcome = "FAIL"; r.gaps = []; });
});
test("missing circuit receipt", () => {
  mutate(notRun, true);
  mutate(r => { notRun(r); r.verdict = "PASS"; });
  mutate(r => { notRun(r); r.findings = [finding()]; });
});
test("PASS needs independence and snapshot", () => {
  mutate(r => { r.producer.execution = "inline"; });
  mutate(r => { r.target.snapshot = null; });
});
test("PASS needs assessed coverage", () => {
  mutate(r => { r.coverage = []; });
  mutate(r => { incomplete(r, "PASS"); Object.assign(r.coverage[0], { applicability: "unknown", requirement: "unknown", outcome: "NOT_RUN" }); });
  mutate(r => { r.coverage = [ruleCheck(rule(), "blocking", "NOT_APPLICABLE", "not_applicable")]; });
});
test("new identity has no prior refs", () => mutate(r => { r.findings = [{ ...finding(), priorRefs: ["old#f-1"] }]; }));
test("execution identity matches execution state", () => mutate(r => { incomplete(r); r.producer.identity = null; r.coverage[0].outcome = "BLOCKED"; }));
test("prior identity and multi-rule mapping", () => {
  const set = (r: any) => { r.verdict = "FAIL"; r.coverage[0].outcome = "FAIL";
    r.findings = [{ ...finding("mapped", [link(), link(local)]), identity: "linked", priorRefs: ["old#f-1"] }]; };
  mutate(set, true); mutate(r => { set(r); r.findings[0].priorRefs = []; });
});
test("mapping states and local-only", () => {
  for (const f of [finding("other", [], "Sources inspected; no match."),
    finding("unresolved", [], "Evidence missing."),
    finding("disputed", [link(), link(rule("AP-050"), "disputed")], "Second link contested."),
    finding("mapped", [link(local)])]) mutate(r => { r.findings = [f]; }, true);
});
test("invalid attribution combinations", () => {
  for (const f of [finding("mapped", [link(rule(), "disputed")]), finding("other", [link()]),
    finding("other"), finding("disputed", [link()]), finding("unresolved", [link()]),
    finding("unresolved")]) mutate(r => { r.findings = [f]; });
});
test("rule reference requires full provenance", () => {
  mutate(r => { delete r.coverage[0].rule.revision; });
  mutate(r => { r.coverage[0].rule.revision = null; });
  mutate(r => { r.coverage[0].id = "AP-011"; });
  // Dynamic membership belongs to the source-aware semantic boundary.
  mutate(r => { r.coverage[0].rule.ruleId = "AP-999"; }, true);
});
test("advisory failure can coexist with PASS", () => {
  mutate(r => { r.coverage.push(ruleCheck(rule("AP-015"), "advisory", "FAIL")); }, true);
  mutate(r => { r.coverage[0].outcome = "FAIL"; });
});
test("advisory failure alone cannot establish FAIL", () => mutate(r => {
  r.coverage = [ruleCheck(rule("AP-015"), "advisory", "FAIL")]; r.verdict = "FAIL";
}));
test("unknown requirement cannot pass", () => {
  mutate(r => { incomplete(r); Object.assign(r.coverage[0], { requirement: "unknown", outcome: "BLOCKED" }); }, true);
  mutate(r => { Object.assign(r.coverage[0], { requirement: "unknown", outcome: "BLOCKED" }); });
});
test("product PASS requires all golden journeys", () => {
  valid(product()); mutate(r => { r.coverage.pop(); }, false, product());
  mutate(r => { delete r.coverage[1].journeyClass; }, false, product());
});
test("circuit coverage ownership", () => {
  mutate(r => { r.coverage.push(journey("happy_path")); });
  mutate(r => { r.coverage[0] = ruleCheck(); }, false, product());
});
test("product PASS rejects duplicate journey classes", () =>
  mutate(r => { r.coverage.push({ ...r.coverage[0], id: "second-happy" }); }, false, product()));
test("non-applicable journey requires evidence", () =>
  mutate(r => { Object.assign(r.coverage[1], { applicability: "not_applicable", outcome: "NOT_APPLICABLE", evidence: [] }); }, false, product()));
test("NOT_RUN cannot claim assessed non-applicability", () => mutate(r => {
  notRun(r); r.coverage = [{ ...journey("happy_path"), applicability: "not_applicable", outcome: "NOT_APPLICABLE" }];
}));
test("duplicate findings rejected", () => mutate(r => { const f = finding(); r.findings = [f, { ...f }]; }));
test("duplicate coverage rejected", () => mutate(r => { r.coverage.push({ ...r.coverage[0] }); }));
test("FAIL requires a blocking failure", () => {
  mutate(r => { r.verdict = "FAIL"; });
  mutate(r => { r.verdict = "FAIL"; r.coverage[0].outcome = "FAIL"; }, true);
});
test("BLOCKED cannot hide confirmed failure", () => {
  mutate(r => { incomplete(r); r.findings = [{ ...finding(), severity: "P1", disposition: "open" }]; });
  mutate(r => { incomplete(r); r.coverage[0].outcome = "FAIL"; });
});
test("historical version not active", () => mutate(r => { r.schemaVersion = 2; }));
test("closed shape", () => mutate(r => { r.rawTranscript = "do not export"; }));
test("rule refs are not a static AP enum", () => {
  const id = schema.$defs.ruleRef.properties.ruleId;
  assert.equal(id.type, "string"); assert.equal(Object.hasOwn(id, "enum"), false);
});
test("every declared field has an authoring description", () => {
  for (const [name, field] of Object.entries<any>(schema.properties)) assert.ok(field.description, name);
  for (const [name, definition] of Object.entries<any>(schema.$defs)) {
    for (const [key, field] of Object.entries<any>(definition.properties ?? {})) assert.ok(field.description, name + "." + key);
  }
});
test("context and ledger use frozen evidence set", () => {
  assert.match(read("skills/arch-context/SKILL.md"), /Review Evidence Set/);
  assert.match(read("skills/arch-ledger/SKILL.md"), /schema v3/i);
  const contract = read("skills/arch-review/references/review-artifact.md");
  for (const token of ["Review Evidence Set", "ruleRef", "advisory"]) assert.ok(contract.includes(token));
});
test("orchestrator and reviewers share v3 coverage", () => {
  for (const skill of ["arch-loop", "arch-review", "arch-implementation-review"]) assert.match(read("skills/" + skill + "/SKILL.md"), /Review Evidence Set/);
  assert.match(read("skills/arch-loop/SKILL.md"), /schema v3/i);
  const p = read("skills/arch-product-review/SKILL.md");
  for (const token of ["happy_path", "empty_state", "error_recovery"]) assert.ok(p.includes(token));
});
test("S9 uses only the two acceptance circuits", () => {
  mutate(r => { r.circuit = "discovery"; r.producer.skill = "arch-review"; });
  mutate(r => { r.stage = "S4"; });
});
test("top-level NOT_APPLICABLE is reserved for S4", () => {
  mutate(r => { r.verdict = "NOT_APPLICABLE"; });
  mutate(r => { r.verdict = "NOT_APPLICABLE"; }, false, product());
  mutate(discovery, true);
});
test("unknown applicability and obligation are independent", () => {
  mutate(r => { incomplete(r); Object.assign(r.coverage[0], { applicability: "unknown", requirement: "blocking", outcome: "BLOCKED" }); }, true);
  mutate(r => { Object.assign(r.coverage[0], { applicability: "unknown", requirement: "blocking", outcome: "PASS" }); });
});
test("all six embedded examples validate", () => {
  const ids = new Set(schema.examples.map((e: any) => e.reviewId));
  for (const id of ["example-pass", "example-fail", "example-other", "example-disputed", "example-incomplete", "example-repeat"]) assert.ok(ids.has(id));
  assert.equal(ids.size, schema.examples.length);
  for (const example of schema.examples) valid(example);
});
test("validation returns native errors and leaves input unchanged", () => {
  const value = { ...receipt(), schemaVersion: 2 }; const before = structuredClone(value);
  const result = validate(value); assert.equal(result.valid, false); assert.ok(result.errors.length);
  assert.deepEqual(value, before); valid(receipt()); assert.ok(result.errors.length);
});
