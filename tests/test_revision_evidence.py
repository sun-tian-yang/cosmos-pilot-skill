"""Software contract tests; fixtures are not scientific results."""
import sys
import tempfile
import unittest
from pathlib import Path

from csrp.models import EvidenceGrade, ProjectState, RunKind
from csrp.runner import ExperimentRunner
from csrp.store import ResearchStore
from test_csrp import prepared_project


class RevisionEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.store = ResearchStore(self.root / "workspace")
        self.project, _ = prepared_project(self.store, self.root)
        self.config = self.root / "config.json"
        self.data = self.root / "data.txt"
        self.config.write_text('{"software_fixture": true}', encoding="utf-8")
        self.data.write_text("software fixture; not physical evidence", encoding="utf-8")
        self.runner = ExperimentRunner(self.store)
        self.store.approve_reproduction(self.project.id, "Fixture test.")
        self.reproduction = self.run_stage(RunKind.REPRODUCTION, "reproduction")
        self.runner.assess_run(self.project.id, self.reproduction.id, {"reproduction-1": "passed"})
        self.runner.accept_reproduction(self.project.id, self.reproduction.id, "Fixture test.")
        self.store.prepare_innovation(self.project.id, "Fixture test.")
        self.run_stage(RunKind.INNOVATION, "experiment")
        self.store.approve_validation(self.project.id, "Fixture test.")
        self.validation = self.run_stage(RunKind.VALIDATION, "validation")
        self.runner.assess_run(self.project.id, self.validation.id, {"validation-1": "passed"})
        self.runner.accept_validation(self.project.id, self.validation.id, "Fixture test.")

    def run_stage(self, kind, name):
        return self.runner.run(
            self.project.id, kind,
            [sys.executable, "-c", f"from pathlib import Path; Path('{name}.txt').write_text('fixture')"],
            cwd=self.root, evidence_grade=EvidenceGrade.PRODUCTION,
            config_paths=[self.config], data_paths=[self.data], result_paths=[f"{name}.txt"],
        )

    def claim(self):
        return self.store.add_claim(self.project.id, "Fixture assertion only.", "validated",
                                    self.validation.result_artifact_ids)

    def test_current_accepted_evidence_can_reach_manuscript_readiness(self):
        self.claim()
        self.assertEqual(self.store.mark_manuscript_ready(self.project.id, "Fixture test.").state,
                         ProjectState.MANUSCRIPT_READY)

    def test_manually_eligible_file_is_not_an_accepted_validation_result(self):
        path = self.root / "unreviewed.txt"
        path.write_text("unreviewed fixture", encoding="utf-8")
        artifact = self.store.add_artifact(self.project.id, "result", path, "fixture", "test",
                                           evidence_eligible=True)
        with self.assertRaises(ValueError):
            self.store.add_claim(self.project.id, "Unsupported fixture.", "validated", [artifact.id])

    def test_changed_result_cannot_support_a_new_validated_claim(self):
        (self.root / "validation.txt").write_text("changed after acceptance", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.claim()

    def test_changed_input_blocks_manuscript_readiness_after_claim_acceptance(self):
        self.claim()
        self.data.write_text("changed input", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.store.mark_manuscript_ready(self.project.id, "Must reject stale evidence.")

    def test_failed_reassessment_blocks_manuscript_readiness(self):
        self.claim()
        self.runner.assess_run(self.project.id, self.validation.id, {"validation-1": "failed"})
        with self.assertRaises(ValueError):
            self.store.mark_manuscript_ready(self.project.id, "Must reject failed evidence.")

    def test_changed_source_blocks_manuscript_readiness(self):
        self.claim()
        (self.root / "main-paper.txt").write_text("changed source", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.store.mark_manuscript_ready(self.project.id, "Must reject changed source.")

    def test_late_finishing_old_run_cannot_bypass_a_correction(self):
        self.store.reopen_project(self.project.id, "validation", "Correction during a run.")
        project = self.store.load(self.project.id)
        run = next(r for r in project.runs if r.id == self.validation.id)
        run.invalidated_at_utc = None  # Simulate a run appended after the correction.
        with self.assertRaisesRegex(ValueError, "predates"):
            self.runner._check_publication_run(project, run, RunKind.VALIDATION)

    def test_human_correction_preserves_history_and_invalidates_dependent_claim(self):
        claim = self.claim()
        original = (self.root / "validation.txt").read_bytes()
        revised = self.store.reopen_project(self.project.id, "validation", "Correct target validation.")
        self.assertEqual(revised.state, ProjectState.INNOVATION_RUNNING)
        self.assertEqual(next(c for c in revised.claims if c.id == claim.id).status, "needs_revalidation")
        self.assertEqual((self.root / "validation.txt").read_bytes(), original)
        self.assertTrue(next(r for r in revised.runs if r.id == self.reproduction.id).accepted_at_utc)
        self.assertIsNone(next(r for r in revised.runs if r.id == self.reproduction.id).invalidated_at_utc)
        self.store.approve_validation(self.project.id, "Rerun after correction.")
        revised = self.store.load(self.project.id)
        revised.state = ProjectState.VALIDATION_RUNNING
        self.store.save(revised)
        with self.assertRaises(ValueError):
            self.runner.accept_validation(self.project.id, self.validation.id, "Old run must not pass.")

    def test_new_validation_after_correction_restores_readiness(self):
        self.claim()
        self.store.reopen_project(self.project.id, "validation", "Correct target validation.")
        self.store.approve_validation(self.project.id, "Run the corrected check.")
        self.validation = self.run_stage(RunKind.VALIDATION, "validation_corrected")
        self.runner.assess_run(self.project.id, self.validation.id, {"validation-1": "passed"})
        self.runner.accept_validation(self.project.id, self.validation.id, "Corrected fixture passed.")
        self.claim()
        self.assertEqual(self.store.mark_manuscript_ready(self.project.id, "Corrected fixture.").state,
                         ProjectState.MANUSCRIPT_READY)

    def test_plan_correction_reopens_source_reproduction(self):
        self.claim()
        revised = self.store.reopen_project(self.project.id, "plan", "Revise scientific assumptions.")
        self.assertEqual(revised.state, ProjectState.PLAN_READY)
        self.assertTrue(all(r.invalidated_at_utc for r in revised.runs))
        self.assertTrue(all(c.status == "needs_revalidation" for c in revised.claims))
        self.assertTrue(revised.decisions[-1].rationale)


if __name__ == "__main__":
    unittest.main()
