from __future__ import annotations
import hashlib
import json
import os
import tempfile
import threading
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4
from .models import (
    AcceptanceCriterion,
    Artifact,
    Claim,
    Decision,
    ExecutionStatus,
    EvidenceGrade,
    ExperimentRun,
    GateStatus,
    Paper,
    PaperRole,
    Project,
    ProjectState,
    ResearchPlan,
    ReproductionScope,
    RunKind,
    VerificationStatus,
    WorkflowTaskStatus,
    project_from_json,
    utc_now,
)


class ResearchStore:
    """Track one local workspace. Use one writer at a time."""

    _write_lock = threading.RLock()

    def __init__(self, root: str | Path):
        self.root = Path(root)
        self.projects_dir = self.root / "projects"
        self.projects_dir.mkdir(parents=True, exist_ok=True)

    def create_project(self, title: str, objective: str, domain: str = "traditional_cosmology") -> Project:
        if not title.strip() or not objective.strip():
            raise ValueError("Project title and objective are required.")
        project = Project.new(title=title, objective=objective, domain=domain)
        if self._project_file(project.id).exists():
            project.id = f"{project.id}-{uuid4().hex[:6]}"
        self.save(project)
        return project

    def list_projects(self) -> list[Project]:
        return [self.load(path.parent.name) for path in sorted(self.projects_dir.glob("*/project.json"))]

    def load(self, project_id: str) -> Project:
        path = self._project_file(project_id)
        if not path.is_file():
            raise FileNotFoundError(path)
        raw = path.read_bytes()
        project = project_from_json(json.loads(raw))
        project._stored_digest = hashlib.sha256(raw).hexdigest()
        return project

    def save(self, project: Project) -> None:
        with self._write_lock:
            directory = self.project_dir(project.id)
            target = self._project_file(project.id)
            current = hashlib.sha256(target.read_bytes()).hexdigest() if target.exists() else None
            if current != getattr(project, "_stored_digest", None):
                raise ValueError("Project changed during this operation; reload and retry.")
            directory.mkdir(parents=True, exist_ok=True)
            project.updated_at_utc = utc_now()
            payload = (json.dumps(project.to_json(), indent=2, sort_keys=True) + "\n").encode("utf-8")
            with tempfile.NamedTemporaryFile(dir=directory, suffix=".tmp", delete=False) as stream:
                temporary = Path(stream.name)
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            try:
                os.replace(temporary, target)
            finally:
                temporary.unlink(missing_ok=True)
            project._stored_digest = hashlib.sha256(payload).hexdigest()

    def add_paper(
        self,
        project_id: str,
        title: str,
        role: PaperRole,
        locator: str,
        authors: list[str] | None = None,
        year: str | None = None,
        notes: str = "",
        source_type: str = "paper",
        verification_status: VerificationStatus = VerificationStatus.UNVERIFIED,
        local_path: str | Path | None = None,
    ) -> Paper:
        project = self.load(project_id)
        if not title.strip() or not locator.strip():
            raise ValueError("Paper title and stable locator are required.")
        paper_path = Path(local_path).resolve() if local_path else None
        if verification_status == VerificationStatus.CONTENT_VERIFIED and paper_path and not paper_path.is_file():
            raise ValueError(f"Verified paper file does not exist: {paper_path}")
        paper = Paper(
            id=f"paper-{uuid4().hex[:8]}",
            title=title,
            role=role,
            locator=locator,
            authors=authors or [],
            year=year,
            notes=notes,
            source_type=source_type,
            verification_status=verification_status,
            local_path=str(paper_path) if paper_path else None,
            sha256=sha256_file(paper_path) if paper_path else None,
        )
        project.papers.append(paper)
        self._advance_literature_gate(project)
        self.save(project)
        return paper

    def verify_paper(
        self,
        project_id: str,
        paper_id: str,
        status: VerificationStatus,
        local_path: str | Path | None = None,
        notes: str | None = None,
    ) -> Paper:
        project = self.load(project_id)
        paper = require_item(project.papers, paper_id, "paper")
        paper.verification_status = status
        if notes is not None:
            paper.notes = notes.strip()
        if local_path:
            resolved = Path(local_path).resolve()
            if not resolved.is_file():
                raise ValueError(f"Paper file does not exist: {resolved}")
            paper.local_path = str(resolved)
            paper.sha256 = sha256_file(resolved)
        self._advance_literature_gate(project)
        self.save(project)
        return paper

    def set_plan(
        self,
        project_id: str,
        research_question: str,
        core_idea: str,
        candidate_claim: str,
        baseline_to_reproduce: str,
        source_paper_ids: list[str],
        reproduction_criteria: list[AcceptanceCriterion],
        validation_criteria: list[AcceptanceCriterion],
        validation_plan: list[str],
        known_limitations: list[str] | None = None,
        selected_idea_id: str | None = None,
        reproduction_scope: ReproductionScope | None = None,
    ) -> ResearchPlan:
        project = self.load(project_id)
        verified_main = {
            paper.id
            for paper in project.papers
            if paper.role == PaperRole.MAIN and paper.verification_status == VerificationStatus.CONTENT_VERIFIED
        }
        if not verified_main:
            raise ValueError("A content-verified main reference paper is required before accepting a research plan.")
        known_papers = {paper.id for paper in project.papers}
        unknown_sources = set(source_paper_ids) - known_papers
        if unknown_sources:
            raise ValueError(f"Unknown source paper IDs: {sorted(unknown_sources)}")
        if not verified_main.intersection(source_paper_ids):
            raise ValueError("The plan source chain must include a content-verified main paper.")
        if not reproduction_criteria or not validation_criteria:
            raise ValueError("Both reproduction and validation criteria are required.")
        if not all((research_question.strip(), core_idea.strip(), candidate_claim.strip(), baseline_to_reproduce.strip())):
            raise ValueError("Research question, core idea, candidate claim, and baseline are required.")
        ensure_unique_criterion_ids(reproduction_criteria + validation_criteria)
        known_candidates = {
            candidate.id: workshop
            for workshop in project.idea_workshops
            for candidate in workshop.candidates
        }
        if selected_idea_id:
            workshop = known_candidates.get(selected_idea_id)
            if not workshop:
                raise ValueError(f"Unknown selected idea ID: {selected_idea_id}")
            if workshop.selected_candidate_id != selected_idea_id:
                raise ValueError("The plan may only link to an idea that has been selected in its workshop.")
        scope = reproduction_scope or ReproductionScope(
            included_components=[baseline_to_reproduce],
            rationale="Minimum relevant scope defined by the accepted baseline.",
            linked_paper_ids=list(source_paper_ids),
            acceptance_criterion_ids=[criterion.id for criterion in reproduction_criteria],
        )
        self._validate_reproduction_scope(
            scope, known_papers, {criterion.id for criterion in reproduction_criteria}
        )
        dag = plan_to_mermaid(core_idea, baseline_to_reproduce, reproduction_criteria, validation_plan)
        plan = ResearchPlan(
            research_question=research_question,
            core_idea=core_idea,
            candidate_claim=candidate_claim,
            baseline_to_reproduce=baseline_to_reproduce,
            source_paper_ids=source_paper_ids,
            reproduction_criteria=reproduction_criteria,
            validation_criteria=validation_criteria,
            validation_plan=validation_plan,
            known_limitations=known_limitations or [],
            dag_mermaid=dag,
            selected_idea_id=selected_idea_id,
            reproduction_scope=scope,
        )
        project.plan = plan
        if project.state == ProjectState.LITERATURE_READY:
            project.transition(ProjectState.PLAN_READY, "Human accepted a source-grounded research plan.")
        elif project.state != ProjectState.PLAN_READY:
            raise ValueError(f"A plan cannot be replaced while the project is in state {project.state}.")
        self.save(project)
        (self.project_dir(project_id) / "plan.mmd").write_text(dag + "\n", encoding="utf-8")
        return plan

    @staticmethod
    def _validate_reproduction_scope(
        scope: ReproductionScope,
        known_paper_ids: set[str],
        reproduction_criterion_ids: set[str],
    ) -> None:
        if scope.strategy != "minimum_relevant":
            raise ValueError("Reproduction strategy must be 'minimum_relevant'.")
        if not scope.included_components or not all(item.strip() for item in scope.included_components):
            raise ValueError("Minimum relevant reproduction requires at least one included component.")
        if not scope.rationale.strip():
            raise ValueError("Minimum relevant reproduction requires a scope rationale.")
        unknown_papers = set(scope.linked_paper_ids) - known_paper_ids
        if unknown_papers:
            raise ValueError(f"Reproduction scope references unknown paper IDs: {sorted(unknown_papers)}")
        unknown_criteria = set(scope.acceptance_criterion_ids) - reproduction_criterion_ids
        if unknown_criteria:
            raise ValueError(f"Reproduction scope references unknown criterion IDs: {sorted(unknown_criteria)}")

    def add_artifact(
        self,
        project_id: str,
        kind: str,
        path: str | Path,
        description: str,
        source: str,
        evidence_eligible: bool = False,
    ) -> Artifact:
        project = self.load(project_id)
        artifact_path = Path(path).resolve()
        if evidence_eligible and not artifact_path.is_file():
            raise ValueError("Evidence-eligible artifacts must be existing files.")
        artifact = Artifact(
            id=f"artifact-{uuid4().hex[:8]}",
            kind=kind,
            path=str(artifact_path),
            description=description,
            source=source,
            sha256=sha256_file(artifact_path) if artifact_path.is_file() else None,
            size_bytes=artifact_path.stat().st_size if artifact_path.is_file() else None,
            evidence_eligible=evidence_eligible,
        )
        project.artifacts.append(artifact)
        self.save(project)
        return artifact

    def add_claim(
        self,
        project_id: str,
        text: str,
        status: str,
        evidence_artifact_ids: list[str] | None = None,
        source_paper_ids: list[str] | None = None,
        caveats: list[str] | None = None,
    ) -> Claim:
        project = self.load(project_id)
        if status not in {"hypothesis", "reproduced", "validated", "rejected"}:
            raise ValueError("Claim status must be one of: hypothesis, reproduced, validated, rejected")
        evidence_ids = evidence_artifact_ids or []
        artifacts = {artifact.id: artifact for artifact in project.artifacts}
        papers = {paper.id for paper in project.papers}
        if set(source_paper_ids or []) - papers:
            raise ValueError("A claim references an unknown paper.")
        if set(evidence_ids) - set(artifacts):
            raise ValueError("A claim references an unknown artifact.")
        if status in {"reproduced", "validated"}:
            if not evidence_ids:
                raise ValueError("Accepted scientific claims must reference evidence artifacts.")
            if any(not artifacts[item].evidence_eligible or not artifacts[item].sha256 for item in evidence_ids):
                raise ValueError("Accepted claims may only use hashed, evidence-eligible artifacts.")
            self._check_claim_runs(project, status, evidence_ids)
        claim = Claim(
            id=f"claim-{uuid4().hex[:8]}",
            text=text,
            status=status,
            evidence_artifact_ids=evidence_ids,
            source_paper_ids=source_paper_ids or [],
            caveats=caveats or [],
        )
        project.claims.append(claim)
        self.save(project)
        return claim

    def approve_reproduction(self, project_id: str, rationale: str) -> Project:
        project = self.load(project_id)
        if project.state != ProjectState.PLAN_READY:
            raise ValueError("Reproduction can only be approved after the plan is ready.")
        project.transition(ProjectState.REPRODUCTION_APPROVED, rationale)
        self.save(project)
        return project

    def prepare_innovation(self, project_id: str, rationale: str) -> Project:
        project = self.load(project_id)
        if project.state != ProjectState.REPRODUCTION_PASSED:
            raise ValueError("Innovation can only be approved after reproduction has passed.")
        project.transition(ProjectState.INNOVATION_APPROVED, rationale)
        self.save(project)
        return project

    def approve_validation(self, project_id: str, rationale: str) -> Project:
        project = self.load(project_id)
        if project.state != ProjectState.INNOVATION_RUNNING:
            raise ValueError("Validation approval requires at least one innovation run.")
        eligible_runs = [
            run
            for run in project.runs
            if run.kind == RunKind.INNOVATION
            and run.execution_status == ExecutionStatus.SUCCEEDED
            and run.result_artifact_ids
        ]
        if not eligible_runs:
            raise ValueError("Validation approval requires a successful innovation run with registered results.")
        project.transition(ProjectState.VALIDATION_APPROVED, rationale)
        self.save(project)
        return project

    def mark_manuscript_ready(self, project_id: str, rationale: str) -> Project:
        if not rationale.strip():
            raise ValueError("A scientific acceptance rationale is required.")
        project = self.load(project_id)
        if project.state != ProjectState.VALIDATION_PASSED:
            raise ValueError("Manuscript readiness requires passed production validation.")
        if not any(claim.status == "validated" and claim.evidence_artifact_ids for claim in project.claims):
            raise ValueError("At least one validated claim with eligible evidence is required.")
        for claim in project.claims:
            if claim.status == "validated":
                self._check_claim_runs(project, claim.status, claim.evidence_artifact_ids)
        project.transition(ProjectState.MANUSCRIPT_READY, rationale)
        self.save(project)
        return project

    @staticmethod
    def _check_claim_runs(project: Project, status: str, artifact_ids: list[str]) -> None:
        expected = RunKind.VALIDATION if status == "validated" else RunKind.REPRODUCTION
        for artifact_id in artifact_ids:
            runs = [run for run in project.runs
                    if artifact_id in run.result_artifact_ids and run.kind == expected
                    and run.accepted_at_utc and not run.invalidated_at_utc]
            if not runs:
                raise ValueError("Claim evidence must come from an accepted scientific run.")
            validate_scientific_run(project, runs[-1], expected, require_accepted=True)

    def reopen_project(self, project_id: str, target: str, rationale: str) -> Project:
        """Record a human correction without deleting historical evidence."""
        targets = {
            "plan": ProjectState.PLAN_READY,
            "reproduction": ProjectState.PLAN_READY,
            "experiment": ProjectState.REPRODUCTION_PASSED,
            "validation": ProjectState.INNOVATION_RUNNING,
        }
        if target not in targets or not rationale.strip():
            raise ValueError("A known revision target and non-empty rationale are required.")
        project = self.load(project_id)
        order = list(ProjectState)
        if project.plan is None or order.index(project.state) < order.index(targets[target]):
            raise ValueError("A correction cannot advance the scientific lifecycle.")
        when = utc_now()
        affected = revision_run_kinds(target)
        for run in project.runs:
            if run.kind in affected:
                run.invalidated_at_utc = when
                run.invalidation_rationale = rationale.strip()
        for claim in project.claims:
            if claim.status == "validated" or (claim.status == "reproduced" and RunKind.REPRODUCTION in affected):
                claim.status = "needs_revalidation"
                claim.caveats.append(f"Human correction ({target}): {rationale.strip()}")
        for task in project.workflow_tasks:
            if task.status in {WorkflowTaskStatus.PENDING, WorkflowTaskStatus.RUNNING}:
                task.status = (WorkflowTaskStatus.PAUSE_REQUESTED
                               if task.status == WorkflowTaskStatus.RUNNING else WorkflowTaskStatus.PAUSED)
                task.guidance.append(f"Human correction ({target}): {rationale.strip()}")
        project.decisions.append(Decision(
            id=str(uuid4()), gate=f"revision_to_{target}", status=GateStatus.BLOCKED,
            rationale=rationale.strip(), actor="human", created_at_utc=when,
        ))
        project.state = targets[target]
        self.save(project)
        for run in project.runs:
            if run.kind in affected and run.manifest_path:
                manifest = Path(run.manifest_path).resolve()
                if manifest.is_file() and manifest.is_relative_to(self.project_dir(project_id).resolve()):
                    manifest.write_text(json.dumps(run.__dict__, indent=2, default=str, sort_keys=True) + "\n",
                                        encoding="utf-8")
        return project

    def project_dir(self, project_id: str) -> Path:
        if not project_id or project_id in {".", ".."} or any(c in project_id for c in "/\\:"):
            raise ValueError("Invalid project ID.")
        root = self.projects_dir.resolve()
        directory = (root / project_id).resolve()
        if directory.parent != root:
            raise ValueError("Project path escapes the workspace.")
        return directory

    def _project_file(self, project_id: str) -> Path:
        return self.project_dir(project_id) / "project.json"

    @staticmethod
    def _advance_literature_gate(project: Project) -> None:
        if project.state != ProjectState.CREATED:
            return
        if any(
            paper.role == PaperRole.MAIN and paper.verification_status == VerificationStatus.CONTENT_VERIFIED
            for paper in project.papers
        ):
            project.transition(
                ProjectState.LITERATURE_READY,
                "At least one main paper has a stable locator and content verification.",
            )


def revision_run_kinds(target: str) -> set[RunKind]:
    if target in {"plan", "reproduction"}:
        return {RunKind.REPRODUCTION, RunKind.INNOVATION, RunKind.VALIDATION}
    if target == "experiment":
        return {RunKind.INNOVATION, RunKind.VALIDATION}
    return {RunKind.VALIDATION}


def validate_scientific_run(project: Project, run: ExperimentRun, expected_kind: RunKind,
                            require_accepted: bool = False) -> None:
    if run.kind != expected_kind or run.execution_status != ExecutionStatus.SUCCEEDED:
        raise ValueError("A successful run of the required scientific kind is needed.")
    if run.evidence_grade != EvidenceGrade.PRODUCTION:
        raise ValueError("Smoke and pilot runs cannot pass a scientific gate.")
    if run.invalidated_at_utc:
        raise ValueError("This run was invalidated by a human correction; rerun the affected calculation.")
    # Also covers an in-flight command that finished after a correction was saved.
    for decision in project.decisions:
        if decision.gate.startswith("revision_to_"):
            target = decision.gate.removeprefix("revision_to_")
            if (run.kind in revision_run_kinds(target)
                    and datetime.fromisoformat(decision.created_at_utc) >= datetime.fromisoformat(run.started_at_utc)):
                raise ValueError("The run predates a relevant human correction.")
    if require_accepted and not run.accepted_at_utc:
        raise ValueError("The scientific run has not been accepted.")
    if not run.config_artifact_ids or not run.data_artifact_ids or not run.result_artifact_ids:
        raise ValueError("A publication-grade run requires hashed config, data, and result artifacts.")
    if project.plan is None:
        raise ValueError("A research plan is required.")
    criteria = (project.plan.reproduction_criteria if expected_kind == RunKind.REPRODUCTION
                else project.plan.validation_criteria)
    if not criteria or any(run.criterion_results.get(item.id) != "passed" for item in criteria):
        raise ValueError("Acceptance criteria are not all passed.")
    artifacts = {item.id: item for item in project.artifacts}
    for artifact_id in set(run.config_artifact_ids + run.data_artifact_ids + run.result_artifact_ids):
        artifact = artifacts.get(artifact_id)
        if artifact is None or not artifact.evidence_eligible or not artifact.sha256:
            raise ValueError("Publication-grade artifacts must exist, be hashed, and be evidence-eligible.")
        path = Path(artifact.path)
        if not path.is_file() or sha256_file(path) != artifact.sha256:
            raise ValueError("Artifact changed or is missing since the run; scientific acceptance is blocked.")
    for paper in project.papers:
        if paper.id in project.plan.source_paper_ids and paper.role == PaperRole.MAIN:
            if paper.verification_status != VerificationStatus.CONTENT_VERIFIED:
                raise ValueError("The main source must remain content-verified.")
            if paper.local_path and paper.sha256:
                path = Path(paper.local_path)
                if not path.is_file() or sha256_file(path) != paper.sha256:
                    raise ValueError("The verified source changed or is missing.")


def require_item(items, item_id: str, label: str):
    for item in items:
        if item.id == item_id:
            return item
    raise ValueError(f"Unknown {label} ID: {item_id}")


def ensure_unique_criterion_ids(criteria: list[AcceptanceCriterion]) -> None:
    ids = [criterion.id for criterion in criteria]
    if any(not item.strip() for item in ids) or len(ids) != len(set(ids)):
        raise ValueError("Acceptance criterion IDs must be non-empty and unique across the plan.")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def plan_to_mermaid(
    core_idea: str,
    baseline: str,
    reproduction_criteria: list[AcceptanceCriterion],
    validation_steps: list[str],
) -> str:
    lines = [
        "flowchart TD",
        f'  A["Core idea: {escape_mermaid(core_idea)}"]',
        f'  B["Reproduce baseline: {escape_mermaid(baseline)}"]',
    ]
    previous = "B"
    for index, criterion in enumerate(reproduction_criteria, start=1):
        node = f"R{index}"
        lines.append(f'  {node}["Reproduction gate: {escape_mermaid(criterion.description)}"]')
        lines.append(f"  {previous} --> {node}")
        previous = node
    lines.extend(
        [
            '  C["Human gate: reproduction accepted"]',
            '  D["Implement sourced modification"]',
            f"  {previous} --> C",
            "  C --> D",
        ]
    )
    previous = "D"
    for index, step in enumerate(validation_steps, start=1):
        node = f"V{index}"
        lines.append(f'  {node}["Validation {index}: {escape_mermaid(step)}"]')
        lines.append(f"  {previous} --> {node}")
        previous = node
    lines.extend(["  A --> B", f'  {previous} --> Z["Evidence ledger and manuscript gate"]'])
    return "\n".join(lines)


def escape_mermaid(text: str) -> str:
    return text.replace('"', "'").replace("\n", " ")
