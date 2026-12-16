"""Native JSON Schema v3 contract tests; semantic source checks live in arch-ledger."""
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "skills/arch-review/references/review.schema.json"
EVIDENCE = {"locator": "fixture:source", "observation": "Observed result."}
AP011 = {
    "namespace": "arch-rules", "ruleId": "AP-011",
    "source": "fixture:arch-rules/AP-011.md", "revision": "fixture-rules-1",
}
AP015 = {
    "namespace": "arch-rules", "ruleId": "AP-015",
    "source": "fixture:arch-rules/AP-015.md", "revision": "fixture-rules-1",
}
AP050 = {
    "namespace": "arch-rules", "ruleId": "AP-050",
    "source": "fixture:arch-rules/AP-050.md", "revision": "fixture-rules-1",
}
LOCAL_MOD = {
    "namespace": "projects-home", "ruleId": "MOD-001",
    "source": "fixture:projects-home/architecture.md#MOD-001",
    "revision": "fixture-workspace-1",
}


def rule_check(rule=None, requirement="blocking", applicability="applicable",
               outcome="PASS", reason="Canonical criterion assessed."):
    return {
        "kind": "rule", "rule": dict(rule or AP011),
        "requirement": requirement, "applicability": applicability,
        "outcome": outcome, "reason": reason, "evidence": [EVIDENCE],
    }


def verification_check(outcome="PASS", applicability="applicable"):
    return {
        "kind": "verification", "id": "source-contract",
        "applicability": applicability, "outcome": outcome,
        "source": "fixture:tests/test_contract.py",
        "reason": "The declared contract check was executed.",
        "evidence": [EVIDENCE],
    }


def journey_check(journey_class, outcome="PASS", applicability="applicable"):
    return {
        "kind": "journey", "id": journey_class,
        "journeyClass": journey_class, "applicability": applicability,
        "outcome": outcome, "source": "fixture:public-surface",
        "reason": "The public journey was exercised.",
        "evidence": [EVIDENCE],
    }


def rule_link(rule=None, status="mapped", reason="The canonical obligation governs this finding."):
    return {"rule": dict(rule or AP011), "status": status, "reason": reason}


def finding(mapping="mapped", links=None, mapping_reason=None):
    value = {
        "occurrenceId": "occ-1", "findingId": "f-1", "identity": "new",
        "priorRefs": [], "title": "Observed contract defect", "severity": "P3",
        "confirmation": "confirmed", "impact": "Bounded contract confusion.",
        "evidence": [EVIDENCE], "ruleMapping": mapping,
        "ruleLinks": [rule_link()] if links is None and mapping == "mapped" else (links or []),
        "disposition": "log-only",
    }
    if mapping_reason is not None:
        value["mappingReason"] = mapping_reason
    return value


def receipt():
    return {
        "schemaVersion": 3, "reviewId": "r-architecture", "roundId": "r",
        "stage": "S9", "circuit": "architecture",
        "target": {
            "repository": "example", "revision": "fixture-head",
            "snapshot": "fixture-head", "scope": "public command",
            "paths": ["README.md"], "scopeKind": "change",
            "baseRevision": "fixture-base", "excludedPaths": [],
        },
        "workflowRevision": "fixture-workflow-7",
        "baseline": {
            "namespace": "arch-rules", "version": "1.1.1",
            "revision": "fixture-rules-1",
        },
        "contextRef": "fixture:context", "planRef": None,
        "producer": {
            "skill": "arch-implementation-review", "execution": "independent",
            "identity": "reviewer-a",
        },
        "completion": "COMPLETE", "verdict": "PASS",
        "coverage": [rule_check(), verification_check()],
        "findings": [], "gaps": [], "residualRisk": [],
    }


def product_receipt():
    value = receipt()
    value.update(
        reviewId="r-product", circuit="product",
        producer={"skill": "arch-product-review", "execution": "independent",
                  "identity": "reviewer-b"},
        coverage=[
            journey_check("happy_path"),
            journey_check("empty_state"),
            journey_check("error_recovery"),
        ],
    )
    return value


class ReviewContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA.read_text())
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema)

    def valid(self, value):
        self.validator.validate(value)

    def invalid(self, value):
        self.assertFalse(self.validator.is_valid(value))

    def test_complete_zero_findings(self):
        self.valid(receipt())

    def test_discovery_can_record_findings(self):
        r = receipt()
        r.update(stage="S4", circuit="discovery", verdict="NOT_APPLICABLE")
        r["producer"] = {
            "skill": "arch-review", "execution": "inline", "identity": "lead",
        }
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
        r.update(
            verdict="FAIL", completion="INCOMPLETE",
            findings=[finding()], gaps=["Required check unavailable."],
        )
        r["coverage"][0]["outcome"] = "FAIL"
        self.valid(r)
        self.invalid(dict(r, gaps=[]))

    def test_missing_circuit_receipt(self):
        r = receipt()
        r.update(
            verdict="NOT_RUN", completion="INCOMPLETE",
            coverage=[], gaps=["Independent reviewer unavailable."],
        )
        r["producer"] = {
            "skill": "arch-product-review", "execution": "not_run",
            "identity": None,
        }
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
        r["coverage"][0].update(
            applicability="unknown", requirement="unknown", outcome="NOT_RUN",
        )
        r.update(
            completion="INCOMPLETE", verdict="PASS",
            gaps=["Applicability could not be resolved."],
        )
        self.invalid(r)
        r = receipt()
        r["coverage"] = [
            rule_check(applicability="not_applicable", outcome="NOT_APPLICABLE")
        ]
        self.invalid(r)

    def test_new_identity_has_no_prior_refs(self):
        r = receipt()
        f = finding()
        f["priorRefs"] = ["review-old#f-1"]
        r["findings"] = [f]
        self.invalid(r)

    def test_execution_identity_matches_execution_state(self):
        r = receipt()
        r["producer"]["identity"] = None
        r.update(completion="INCOMPLETE", verdict="BLOCKED", gaps=["Evidence gap."])
        r["coverage"][0]["outcome"] = "BLOCKED"
        self.invalid(r)

    def test_prior_identity_and_multi_rule_mapping(self):
        r = receipt()
        f = finding(links=[
            rule_link(AP011),
            rule_link(LOCAL_MOD, reason="Workspace MOD-001 applies to the changed boundary."),
        ])
        f.update(identity="linked", priorRefs=["review-old#f-1"])
        r.update(verdict="FAIL", findings=[f])
        r["coverage"][0]["outcome"] = "FAIL"
        self.valid(r)
        f["priorRefs"] = []
        self.invalid(r)

    def test_mapping_states_and_local_only(self):
        cases = [
            finding(mapping="other", links=[],
                    mapping_reason="Pinned baseline and local policies were inspected; no rule matches."),
            finding(mapping="unresolved", links=[],
                    mapping_reason="The public evidence is insufficient to identify a governing rule."),
            finding(mapping="disputed", links=[
                rule_link(AP011),
                rule_link(AP050, status="disputed",
                          reason="The candidate rule may not govern this boundary."),
            ], mapping_reason="The AP-050 relationship is contested."),
            finding(links=[rule_link(LOCAL_MOD)]),
        ]
        for item in cases:
            r = receipt()
            r["findings"] = [item]
            self.valid(r)

    def test_invalid_mapping_combinations(self):
        bad = [
            finding(links=[rule_link(AP011, status="disputed")]),
            finding(mapping="other", links=[rule_link()]),
            finding(mapping="other", links=[]),
            finding(mapping="disputed", links=[rule_link()]),
            finding(mapping="unresolved", links=[rule_link()]),
            finding(mapping="unresolved", links=[]),
        ]
        for item in bad:
            r = receipt()
            r["findings"] = [item]
            self.invalid(r)

    def test_rule_reference_requires_full_provenance(self):
        r = receipt()
        del r["coverage"][0]["rule"]["revision"]
        self.invalid(r)
        r = receipt()
        r["coverage"][0]["rule"]["revision"] = None
        self.invalid(r)
        r = receipt()
        r["coverage"][0]["id"] = "AP-011"
        self.invalid(r)
        r = receipt()
        # Catalog membership is dynamic and checked against the pinned source by arch-ledger.
        r["coverage"][0]["rule"]["ruleId"] = "AP-999"
        self.valid(r)

    def test_advisory_failure_can_coexist_with_pass(self):
        r = receipt()
        r["coverage"].append(
            rule_check(AP015, requirement="advisory", outcome="FAIL",
                       reason="Guideline is unmet; retained as advisory evidence.")
        )
        self.valid(r)
        r["coverage"][0]["outcome"] = "FAIL"
        self.invalid(r)

    def test_advisory_failure_does_not_establish_fail_verdict(self):
        r = receipt()
        r["coverage"] = [
            rule_check(AP015, requirement="advisory", outcome="FAIL")
        ]
        r.update(verdict="FAIL")
        self.invalid(r)

    def test_unknown_requirement_cannot_pass(self):
        r = receipt()
        r["coverage"][0].update(requirement="unknown", outcome="BLOCKED")
        r.update(
            completion="INCOMPLETE", verdict="BLOCKED",
            gaps=["Rule obligation could not be resolved."],
        )
        self.valid(r)
        r.update(completion="COMPLETE", verdict="PASS", gaps=[])
        self.invalid(r)

    def test_product_pass_requires_all_golden_journeys(self):
        self.valid(product_receipt())
        r = product_receipt()
        r["coverage"].pop()
        self.invalid(r)
        r = product_receipt()
        r["coverage"][1].pop("journeyClass")
        self.invalid(r)

    def test_circuit_coverage_ownership(self):
        r = receipt()
        r["coverage"].append(journey_check("happy_path"))
        self.invalid(r)
        r = product_receipt()
        r["coverage"][0] = rule_check()
        self.invalid(r)

    def test_product_pass_rejects_duplicate_journey_classes(self):
        r = product_receipt()
        duplicate = dict(r["coverage"][0], id="second-happy-path")
        r["coverage"].append(duplicate)
        self.invalid(r)

    def test_product_not_applicable_journey_needs_evidence(self):
        r = product_receipt()
        r["coverage"][1].update(
            applicability="not_applicable", outcome="NOT_APPLICABLE", evidence=[],
        )
        self.invalid(r)

    def test_not_run_cannot_claim_not_applicable_coverage(self):
        r = receipt()
        r.update(
            circuit="product", verdict="NOT_RUN", completion="INCOMPLETE",
            producer={"skill":"arch-product-review","execution":"not_run","identity":None},
            coverage=[journey_check("happy_path", outcome="NOT_APPLICABLE", applicability="not_applicable")],
            gaps=["Product review was not executed."],
        )
        self.invalid(r)

    def test_duplicate_findings_rejected(self):
        r = receipt()
        f = finding()
        r["findings"] = [f, dict(f)]
        self.invalid(r)

    def test_duplicate_coverage_rejected(self):
        r = receipt()
        r["coverage"].append(dict(r["coverage"][0]))
        self.invalid(r)

    def test_fail_requires_actual_blocking_failure(self):
        r = receipt()
        self.invalid(dict(r, verdict="FAIL"))
        r["coverage"][0]["outcome"] = "FAIL"
        self.valid(dict(r, verdict="FAIL"))

    def test_blocked_cannot_hide_confirmed_failure(self):
        r = receipt()
        r.update(
            verdict="BLOCKED", completion="INCOMPLETE",
            gaps=["Another check is unavailable."], findings=[finding()],
        )
        r["findings"][0].update(
            severity="P1", confirmation="confirmed", disposition="open",
        )
        self.invalid(r)
        r["findings"] = []
        r["coverage"][0]["outcome"] = "FAIL"
        self.invalid(r)

    def test_historical_schema_version_not_active(self):
        self.invalid(dict(receipt(), schemaVersion=2))

    def test_closed_shape(self):
        self.invalid(dict(receipt(), rawTranscript="must not export"))

    def test_rule_refs_are_not_a_static_ap_enum(self):
        rule_id = self.schema["$defs"]["ruleRef"]["properties"]["ruleId"]
        self.assertEqual(rule_id["type"], "string")
        self.assertNotIn("enum", rule_id)

    def test_every_field_has_authoring_description(self):
        for name, definition in self.schema["properties"].items():
            self.assertTrue(definition.get("description"), name)
        for definition_name, definition in self.schema["$defs"].items():
            for name, field in definition.get("properties", {}).items():
                self.assertTrue(field.get("description"), f"{definition_name}.{name}")

    def test_context_and_ledger_use_frozen_review_evidence_set(self):
        context = (ROOT / "skills/arch-context/SKILL.md").read_text()
        ledger = (ROOT / "skills/arch-ledger/SKILL.md").read_text()
        artifact = (ROOT / "skills/arch-review/references/review-artifact.md").read_text()
        self.assertIn("Review Evidence Set", context)
        self.assertIn("Review Evidence Set", artifact)
        self.assertIn("schema v3", ledger.lower())
        self.assertIn("ruleRef", artifact)
        self.assertIn("advisory", artifact)

    def test_orchestrator_and_reviewers_share_v3_coverage_contract(self):
        loop = (ROOT / "skills/arch-loop/SKILL.md").read_text()
        review = (ROOT / "skills/arch-review/SKILL.md").read_text()
        implementation = (ROOT / "skills/arch-implementation-review/SKILL.md").read_text()
        product = (ROOT / "skills/arch-product-review/SKILL.md").read_text()
        self.assertIn("Review Evidence Set", loop)
        self.assertIn("schema v3", loop.lower())
        self.assertIn("Review Evidence Set", review)
        self.assertIn("Review Evidence Set", implementation)
        self.assertIn("happy_path", product)
        self.assertIn("empty_state", product)
        self.assertIn("error_recovery", product)

    def test_s9_circuit_is_one_of_two_acceptance_circuits(self):
        r = receipt()
        r.update(circuit="discovery")
        r["producer"] = {
            "skill": "arch-review", "execution": "independent",
            "identity": "reviewer-a",
        }
        self.invalid(r)

        r = receipt()
        r.update(stage="S4")
        self.invalid(r)

    def test_not_applicable_verdict_is_reserved_for_s4_discovery(self):
        r = receipt()
        r.update(verdict="NOT_APPLICABLE")
        self.invalid(r)

        r = product_receipt()
        r.update(verdict="NOT_APPLICABLE")
        self.invalid(r)

        r = receipt()
        r.update(stage="S4", circuit="discovery", verdict="NOT_APPLICABLE")
        r["producer"] = {
            "skill": "arch-review", "execution": "inline", "identity": "lead",
        }
        self.valid(r)

    def test_unknown_applicability_and_requirement_are_independent(self):
        r = receipt()
        r["coverage"][0].update(
            applicability="unknown", requirement="blocking", outcome="BLOCKED",
        )
        r.update(
            completion="INCOMPLETE", verdict="BLOCKED",
            gaps=["Applicability could not be resolved."],
        )
        self.valid(r)

        r = receipt()
        r["coverage"][0].update(
            applicability="unknown", requirement="blocking", outcome="PASS",
        )
        self.invalid(r)

    def test_embedded_examples_validate(self):
        examples = self.schema.get("examples", [])
        self.assertGreaterEqual(len(examples), 6)
        self.assertTrue({
            "example-pass", "example-fail", "example-other",
            "example-disputed", "example-incomplete", "example-repeat",
        }.issubset({example["reviewId"] for example in examples}))
        self.assertEqual(len({example["reviewId"] for example in examples}), len(examples))
        for example in examples:
            self.valid(example)


if __name__ == "__main__":
    unittest.main()
