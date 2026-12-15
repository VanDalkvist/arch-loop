"""Native JSON Schema contract tests; these do not execute agent workflows."""
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "skills/arch-review/references/review.schema.json"
EVIDENCE = {"locator": "fixture:public-journey", "observation": "Observed result."}
LINK = {"namespace": "rules", "ruleId": "AP-011", "source": "fixture:rules",
        "revision": "fixture-rules-1", "status": "mapped", "reason": "Applicable boundary."}

def receipt():
    return {
        "schemaVersion": 2, "reviewId": "r-architecture", "roundId": "r",
        "stage": "S9", "circuit": "architecture",
        "target": {"repository": "example", "revision": "fixture-head",
                   "snapshot": "fixture-head", "scope": "public command", "paths": ["README.md"],
                   "scopeKind": "change", "baseRevision": "fixture-base", "excludedPaths": []},
        "workflowRevision": "fixture-workflow", "baseline": {
            "namespace": "rules", "version": "1.0.0", "revision": "fixture-rules-1"},
        "contextRef": "fixture:context", "planRef": None,
        "producer": {"skill": "arch-implementation-review", "execution": "independent",
                     "identity": "reviewer-a"},
        "completion": "COMPLETE", "verdict": "PASS",
        "coverage": [{"id": "AP-011", "kind": "rule", "applicability": "applicable",
                      "outcome": "PASS", "source": "fixture:rules", "reason": "Boundary checked.",
                      "evidence": [EVIDENCE]}],
        "findings": [], "gaps": [], "residualRisk": []}

def finding():
    return {"occurrenceId": "occ-1", "findingId": "f-1", "identity": "new",
            "priorRefs": [], "title": "Boundary violation", "severity": "P1",
            "confirmation": "confirmed", "impact": "Broken contract.", "evidence": [EVIDENCE],
            "ruleMapping": "mapped", "ruleLinks": [LINK], "disposition": "open"}

class ReviewContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schema = json.loads(SCHEMA.read_text())
        Draft202012Validator.check_schema(schema)
        cls.validator = Draft202012Validator(schema)

    def valid(self, value):
        self.validator.validate(value)

    def invalid(self, value):
        self.assertFalse(self.validator.is_valid(value))

    def test_complete_zero_findings(self):
        self.valid(receipt())

    def test_discovery_can_record_findings(self):
        r = receipt()
        r.update(stage="S4", circuit="discovery", verdict="NOT_APPLICABLE")
        r["producer"] = {"skill": "arch-review", "execution": "inline", "identity": "lead"}
        r["findings"] = [finding()]
        self.valid(r)

    def test_failed_review_preserves_original_finding(self):
        r = receipt()
        r.update(verdict="FAIL", findings=[finding()])
        r["coverage"][0]["outcome"] = "FAIL"
        self.valid(r)
        self.invalid(dict(r, verdict="PASS"))

    def test_incomplete_failure(self):
        r = receipt()
        r.update(verdict="FAIL", completion="INCOMPLETE", findings=[finding()], gaps=["Other test unavailable."])
        self.valid(r)
        self.invalid(dict(r, gaps=[]))

    def test_missing_circuit_receipt(self):
        r = receipt()
        r.update(verdict="NOT_RUN", completion="INCOMPLETE", coverage=[], gaps=["No independent host."])
        r["producer"] = {"skill": "arch-product-review", "execution": "not_run", "identity": None}
        r["circuit"] = "product"
        self.valid(r)
        self.invalid(dict(r, verdict="PASS"))
        self.invalid(dict(r, findings=[finding()]))

    def test_no_pass_without_independence_or_snapshot(self):
        r = receipt()
        r["producer"]["execution"] = "inline"
        self.invalid(r)
        r = receipt()
        r["target"]["snapshot"] = None
        self.invalid(r)

    def test_no_pass_on_empty_or_unknown_coverage(self):
        r = receipt()
        self.invalid(dict(r, coverage=[]))
        r["coverage"][0].update(applicability="unknown", outcome="NOT_RUN")
        self.invalid(r)
        r = receipt()
        r["coverage"][0].update(applicability="not_applicable", outcome="NOT_APPLICABLE")
        self.invalid(r)

    def test_prior_identity_and_multi_rule_mapping(self):
        r = receipt()
        f = finding()
        f.update(identity="linked", priorRefs=["review-old#f-1"])
        f["ruleLinks"] = [LINK, dict(LINK, ruleId="AP-020")]
        r.update(verdict="FAIL", findings=[f])
        self.valid(r)
        f["priorRefs"] = []
        self.invalid(r)

    def test_unresolved_identity_and_other(self):
        r = receipt()
        f = finding()
        f.update(identity="unresolved", findingId=None, ruleMapping="other", ruleLinks=[])
        r.update(verdict="FAIL", findings=[f])
        self.valid(r)
        f["findingId"] = "invented-id"
        self.invalid(r)

    def test_evidence_and_safe_id_required(self):
        r = receipt()
        self.invalid(dict(r, reviewId="../escape"))
        r["coverage"][0]["evidence"] = []
        self.invalid(r)
        r = receipt()
        r["coverage"][0]["source"] = None
        self.invalid(r)

    def test_fail_requires_actual_failure(self):
        r = receipt()
        self.invalid(dict(r, verdict="FAIL"))
        r["coverage"][0]["outcome"] = "FAIL"
        self.valid(dict(r, verdict="FAIL"))

    def test_producer_matches_circuit(self):
        r = receipt()
        r["circuit"] = "product"
        self.invalid(r)
        r["producer"]["skill"] = "arch-product-review"
        r["coverage"][0].update(kind="journey", id="happy")
        self.valid(r)

    def test_discovery_completion_consistent(self):
        r = receipt()
        r.update(stage="S4", circuit="discovery", verdict="NOT_APPLICABLE",
                 completion="INCOMPLETE", gaps=["missing scope"])
        r["producer"].update(skill="arch-review", execution="inline")
        self.invalid(r)
        self.valid(dict(r, verdict="BLOCKED"))
        r.update(completion="COMPLETE", gaps=[])
        r["target"].update(revision=None, snapshot=None)
        self.invalid(r)

    def test_duplicate_coverage_rejected(self):
        r = receipt()
        r["coverage"].append(dict(r["coverage"][0]))
        self.invalid(r)

    def test_product_pass_requires_journey(self):
        r = receipt()
        r["circuit"] = "product"
        r["producer"]["skill"] = "arch-product-review"
        self.invalid(r)
        r["coverage"].append(dict(r["coverage"][0], id="happy", kind="journey"))
        self.valid(r)

    def test_review_scope_requires_base_for_complete_change(self):
        r = receipt()
        r["target"]["baseRevision"] = None
        self.invalid(r)
        r.update(verdict="BLOCKED", completion="INCOMPLETE", gaps=["missing base"])
        self.valid(r)
        r = receipt()
        r["target"].update(scopeKind="repository", baseRevision=None)
        self.valid(r)
        r["target"]["baseRevision"] = "unrelated-base"
        self.invalid(r)

    def test_blocked_cannot_hide_confirmed_failure(self):
        r = receipt()
        r.update(verdict="BLOCKED", completion="INCOMPLETE", gaps=["missing other evidence"],
                 findings=[finding()])
        self.invalid(r)
        self.valid(dict(r, verdict="FAIL"))

    def test_unresolved_blocking_finding_prevents_pass(self):
        r = receipt()
        f = finding()
        f["confirmation"] = "unresolved"
        r["findings"] = [f]
        self.invalid(r)
        r.update(verdict="BLOCKED", completion="INCOMPLETE", gaps=["unresolved finding"])
        self.valid(r)

    def test_historical_schema_version_not_active(self):
        self.invalid(dict(receipt(), schemaVersion=1))

    def test_closed_shape(self):
        self.invalid(dict(receipt(), rawTranscript="must not export"))

if __name__ == "__main__":
    unittest.main()
