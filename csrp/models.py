from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class StrEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class ProjectState(StrEnum):
    CREATED = "created"
    LITERATURE_READY = "literature_ready"
    PLAN_READY = "plan_ready"
    REPRODUCTION_APPROVED = "reproduction_approved"
    REPRODUCTION_RUNNING = "reproduction_running"
    REPRODUCTION_PASSED = "reproduction_passed"
    INNOVATION_APPROVED = "innovation_approved"
    INNOVATION_RUNNING = "innovation_running"
    VALIDATION_APPROVED = "validation_approved"
    VALIDATION_RUNNING = "validation_running"
    VALIDATION_PASSED = "validation_passed"
    MANUSCRIPT_READY = "manuscript_ready"


class PaperRole(StrEnum):
    MAIN = "main"
    AUXILIARY = "auxiliary"
    SEARCH_DISCOVERED = "search_discovered"


class VerificationStatus(StrEnum):
    UNVERIFIED = "unverified"
    METADATA_VERIFIED = "metadata_verified"
    CONTENT_VERIFIED = "content_verified"


class GateStatus(StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    PASSED = "passed"
    FAILED = "failed"
    BLOCKED = "blocked"


class RunKind(StrEnum):
    REPRODUCTION = "reproduction"
    INNOVATION = "innovation"
    VALIDATION = "validation"
    SMOKE = "smoke"


class EvidenceGrade(StrEnum):
    SMOKE = "smoke"
    PILOT = "pilot"
    PRODUCTION = "production"


class ExecutionStatus(StrEnum):
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"


class AgentStage(StrEnum):
    LITERATURE = "literature"
    DESIGN = "design"
    REPRODUCTION = "reproduction"
    INNOVATION = "innovation"
    VALIDATION = "validation"
    REVIEW = "review"
    WRITING = "writing"


class IdeaOrigin(StrEnum):
    HUMAN = "human"
    AI = "ai"
    HYBRID = "hybrid"


class CollaborationMode(StrEnum):
    HUMAN_LED = "human_led"
    COLLABORATIVE = "collaborative"
    AI_LED = "ai_led"


class AutomationMode(StrEnum):
    MANUAL = "manual"
    CHECKPOINTED = "checkpointed"
    AUTO = "auto"


class WorkflowTaskStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    PAUSE_REQUESTED = "pause_requested"
    PAUSED = "paused"
    FAILED = "failed"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class DataSourceStatus(StrEnum):
    CANDIDATE = "candidate"
    SELECTED = "selected"
    AVAILABLE = "available"
    VERIFIED = "verified"
    REJECTED = "rejected"


class WorkspaceDraftStatus(StrEnum):
    PENDING = "pending"
    NEEDS_REVISION = "needs_revision"
    APPLIED = "applied"
    IGNORED = "ignored"


ALLOWED_TRANSITIONS: dict[ProjectState, set[ProjectState]] = {
    ProjectState.CREATED: {ProjectState.LITERATURE_READY},
    ProjectState.LITERATURE_READY: {ProjectState.PLAN_READY},
    ProjectState.PLAN_READY: {ProjectState.REPRODUCTION_APPROVED},
    ProjectState.REPRODUCTION_APPROVED: {ProjectState.REPRODUCTION_RUNNING},
    ProjectState.REPRODUCTION_RUNNING: {ProjectState.REPRODUCTION_PASSED},
    ProjectState.REPRODUCTION_PASSED: {ProjectState.INNOVATION_APPROVED},
    ProjectState.INNOVATION_APPROVED: {ProjectState.INNOVATION_RUNNING},
    ProjectState.INNOVATION_RUNNING: {ProjectState.VALIDATION_APPROVED},
    ProjectState.VALIDATION_APPROVED: {ProjectState.VALIDATION_RUNNING},
    ProjectState.VALIDATION_RUNNING: {ProjectState.VALIDATION_PASSED},
    ProjectState.VALIDATION_PASSED: {ProjectState.MANUSCRIPT_READY},
}


@dataclass
class Paper:
    id: str
    title: str
    role: PaperRole
    locator: str
    authors: list[str] = field(default_factory=list)
    year: str | None = None
    notes: str = ""
    source_type: str = "paper"
    verification_status: VerificationStatus = VerificationStatus.UNVERIFIED
    local_path: str | None = None
    sha256: str | None = None
    added_at_utc: str = field(default_factory=utc_now)


@dataclass
class Artifact:
    id: str
    kind: str
    path: str
    description: str
    source: str
    created_at_utc: str = field(default_factory=utc_now)
    sha256: str | None = None
    size_bytes: int | None = None
    evidence_eligible: bool = False


@dataclass
class Claim:
    id: str
    text: str
    status: str
    evidence_artifact_ids: list[str] = field(default_factory=list)
    source_paper_ids: list[str] = field(default_factory=list)
    caveats: list[str] = field(default_factory=list)
    created_at_utc: str = field(default_factory=utc_now)


@dataclass
class Decision:
    id: str
    gate: str
    status: GateStatus
    rationale: str
    actor: str = "human"
    created_at_utc: str = field(default_factory=utc_now)


@dataclass
class AcceptanceCriterion:
    id: str
    description: str
    source_paper_id: str | None = None
    metric: str | None = None
    target: str | None = None
    tolerance: str | None = None


@dataclass
class IdeaCandidate:
    id: str
    title: str
    hypothesis: str
    origin: IdeaOrigin
    source_paper_ids: list[str] = field(default_factory=list)
    relation_to_prior_work: str = ""
    minimum_reproduction: list[str] = field(default_factory=list)
    innovation_step: str = ""
    falsification_tests: list[str] = field(default_factory=list)
    domain_validation_checks: list[str] = field(default_factory=list)
    risks: list[str] = field(default_factory=list)


@dataclass
class IdeaWorkshop:
    id: str
    human_idea: str
    guidance: str
    collaboration_mode: CollaborationMode
    candidates: list[IdeaCandidate]
    recommended_candidate_id: str | None = None
    recommendation_rationale: str = ""
    selected_candidate_id: str | None = None
    selection_rationale: str = ""
    auto_select_if_human_empty: bool = True
    provider: str = ""
    model: str = ""
    artifact_id: str | None = None
    created_at_utc: str = field(default_factory=utc_now)


@dataclass
class ReproductionScope:
    strategy: str = "minimum_relevant"
    included_components: list[str] = field(default_factory=list)
    excluded_components: list[str] = field(default_factory=list)
    rationale: str = ""
    linked_paper_ids: list[str] = field(default_factory=list)
    acceptance_criterion_ids: list[str] = field(default_factory=list)


@dataclass
class ExperimentRun:
    id: str
    kind: RunKind
    evidence_grade: EvidenceGrade
    command: list[str]
    execution_status: ExecutionStatus
    started_at_utc: str
    finished_at_utc: str | None = None
    return_code: int | None = None
    cwd: str | None = None
    stdout_path: str | None = None
    stderr_path: str | None = None
    manifest_path: str | None = None
    config_artifact_ids: list[str] = field(default_factory=list)
    data_artifact_ids: list[str] = field(default_factory=list)
    result_artifact_ids: list[str] = field(default_factory=list)
    criterion_results: dict[str, str] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)
    accepted_at_utc: str | None = None
    acceptance_rationale: str = ""
    invalidated_at_utc: str | None = None
    invalidation_rationale: str = ""


@dataclass
class ResearchPlan:
    research_question: str
    core_idea: str
    candidate_claim: str
    baseline_to_reproduce: str
    source_paper_ids: list[str]
    reproduction_criteria: list[AcceptanceCriterion]
    validation_criteria: list[AcceptanceCriterion]
    validation_plan: list[str]
    known_limitations: list[str]
    dag_mermaid: str
    selected_idea_id: str | None = None
    reproduction_scope: ReproductionScope = field(default_factory=ReproductionScope)
    created_at_utc: str = field(default_factory=utc_now)


@dataclass
class AgentOutput:
    id: str
    stage: AgentStage
    provider: str
    model: str
    prompt_sha256: str
    artifact_id: str
    prompt_profile_version: str = ""
    created_at_utc: str = field(default_factory=utc_now)


@dataclass
class PlanConversationMessage:
    id: str
    role: str
    content: str
    provider: str = ""
    model: str = ""
    artifact_id: str | None = None
    created_at_utc: str = field(default_factory=utc_now)


@dataclass
class WorkspaceDraft:
    id: str
    kind: str
    payload: dict[str, Any]
    source_message_id: str
    status: WorkspaceDraftStatus = WorkspaceDraftStatus.PENDING
    validation_errors: list[str] = field(default_factory=list)
    created_at_utc: str = field(default_factory=utc_now)
    applied_at_utc: str | None = None


@dataclass
class WorkflowCheckpoint:
    stage: AgentStage
    status: str
    instruction: str = ""
    agent_output_id: str | None = None
    artifact_id: str | None = None
    error: str | None = None
    started_at_utc: str = field(default_factory=utc_now)
    finished_at_utc: str | None = None


@dataclass
class WorkflowTask:
    id: str
    stages: list[AgentStage]
    mode: AutomationMode
    provider: str
    model: str
    status: WorkflowTaskStatus = WorkflowTaskStatus.PENDING
    current_index: int = 0
    guidance: list[str] = field(default_factory=list)
    checkpoints: list[WorkflowCheckpoint] = field(default_factory=list)
    last_error: str | None = None
    created_at_utc: str = field(default_factory=utc_now)
    updated_at_utc: str = field(default_factory=utc_now)


@dataclass
class ResearchDataSource:
    id: str
    name: str
    purpose: str
    source_kind: str
    locator: str
    proposed_by: str
    acquisition_mode: str
    status: DataSourceStatus = DataSourceStatus.CANDIDATE
    paper_id: str | None = None
    local_path: str | None = None
    sha256: str | None = None
    notes: str = ""
    created_at_utc: str = field(default_factory=utc_now)


@dataclass
class Project:
    id: str
    title: str
    objective: str
    domain: str = "traditional_cosmology"
    state: ProjectState = ProjectState.CREATED
    created_at_utc: str = field(default_factory=utc_now)
    updated_at_utc: str = field(default_factory=utc_now)
    papers: list[Paper] = field(default_factory=list)
    artifacts: list[Artifact] = field(default_factory=list)
    claims: list[Claim] = field(default_factory=list)
    decisions: list[Decision] = field(default_factory=list)
    runs: list[ExperimentRun] = field(default_factory=list)
    agent_outputs: list[AgentOutput] = field(default_factory=list)
    idea_workshops: list[IdeaWorkshop] = field(default_factory=list)
    workflow_tasks: list[WorkflowTask] = field(default_factory=list)
    data_sources: list[ResearchDataSource] = field(default_factory=list)
    plan_conversation: list[PlanConversationMessage] = field(default_factory=list)
    workspace_drafts: list[WorkspaceDraft] = field(default_factory=list)
    plan: ResearchPlan | None = None

    @classmethod
    def new(cls, title: str, objective: str, domain: str = "traditional_cosmology") -> "Project":
        return cls(id=slug_id(title), title=title, objective=objective, domain=domain)

    def transition(self, target: ProjectState, rationale: str, actor: str = "human") -> None:
        allowed = ALLOWED_TRANSITIONS.get(self.state, set())
        if target not in allowed:
            raise ValueError(f"Cannot transition project {self.id} from {self.state} to {target}")
        previous = self.state
        self.state = target
        self.updated_at_utc = utc_now()
        self.decisions.append(
            Decision(
                id=str(uuid4()),
                gate=f"{previous.value}_to_{target.value}",
                status=GateStatus.APPROVED,
                rationale=rationale,
                actor=actor,
            )
        )

    def to_json(self) -> dict[str, Any]:
        return asdict(self)


def slug_id(text: str) -> str:
    normalized = "".join(ch.lower() if ch.isalnum() else "-" for ch in text.strip())
    compact = "-".join(part for part in normalized.split("-") if part)
    return compact[:64] or f"project-{uuid4().hex[:8]}"


def _criterion_from_json(payload: dict[str, Any]) -> AcceptanceCriterion:
    return AcceptanceCriterion(**payload)


def _candidate_from_json(payload: dict[str, Any]) -> IdeaCandidate:
    return IdeaCandidate(**{**payload, "origin": IdeaOrigin(payload.get("origin", "ai"))})


def _workshop_from_json(payload: dict[str, Any]) -> IdeaWorkshop:
    return IdeaWorkshop(
        **{
            **payload,
            "collaboration_mode": CollaborationMode(payload.get("collaboration_mode", "collaborative")),
            "candidates": [_candidate_from_json(item) for item in payload.get("candidates", [])],
        }
    )


def _scope_from_json(payload: dict[str, Any] | None, plan: dict[str, Any]) -> ReproductionScope:
    if payload:
        return ReproductionScope(**payload)
    baseline = plan.get("baseline_to_reproduce", "")
    return ReproductionScope(
        included_components=[baseline] if baseline else [],
        rationale="Migrated from a legacy plan that stored only a baseline description.",
        linked_paper_ids=plan.get("source_paper_ids", []),
        acceptance_criterion_ids=[item.get("id", "") for item in plan.get("reproduction_criteria", [])],
    )


def project_from_json(payload: dict[str, Any]) -> Project:
    project = Project(
        id=payload["id"],
        title=payload["title"],
        objective=payload["objective"],
        domain=payload.get("domain", "traditional_cosmology"),
        state=ProjectState(payload.get("state", ProjectState.CREATED)),
        created_at_utc=payload.get("created_at_utc", utc_now()),
        updated_at_utc=payload.get("updated_at_utc", utc_now()),
    )
    project.papers = [
        Paper(
            **{
                **item,
                "role": PaperRole(item["role"]),
                "verification_status": VerificationStatus(item.get("verification_status", "unverified")),
            }
        )
        for item in payload.get("papers", [])
    ]
    project.artifacts = [Artifact(**item) for item in payload.get("artifacts", [])]
    project.claims = [Claim(**item) for item in payload.get("claims", [])]
    project.decisions = [
        Decision(**{**item, "status": GateStatus(item["status"])}) for item in payload.get("decisions", [])
    ]
    project.runs = [_run_from_json(item) for item in payload.get("runs", [])]
    project.agent_outputs = [
        AgentOutput(**{**item, "stage": AgentStage(item["stage"])}) for item in payload.get("agent_outputs", [])
    ]
    project.idea_workshops = [_workshop_from_json(item) for item in payload.get("idea_workshops", [])]
    project.workflow_tasks = [_workflow_task_from_json(item) for item in payload.get("workflow_tasks", [])]
    project.data_sources = [
        ResearchDataSource(
            **{
                **item,
                "status": DataSourceStatus(item.get("status", "candidate")),
            }
        )
        for item in payload.get("data_sources", [])
    ]
    project.plan_conversation = [
        PlanConversationMessage(**item) for item in payload.get("plan_conversation", [])
    ]
    project.workspace_drafts = [
        WorkspaceDraft(
            **{
                **item,
                "status": WorkspaceDraftStatus(item.get("status", "pending")),
            }
        )
        for item in payload.get("workspace_drafts", [])
    ]
    plan = payload.get("plan")
    if plan:
        project.plan = ResearchPlan(
            **{
                **plan,
                "research_question": plan.get("research_question", project.objective),
                "candidate_claim": plan.get("candidate_claim", plan.get("core_idea", "")),
                "source_paper_ids": plan.get("source_paper_ids", []),
                "reproduction_criteria": [
                    _criterion_from_json(item) for item in plan.get("reproduction_criteria", [])
                ],
                "validation_criteria": [
                    _criterion_from_json(item) for item in plan.get("validation_criteria", [])
                ],
                "known_limitations": plan.get("known_limitations", []),
                "selected_idea_id": plan.get("selected_idea_id"),
                "reproduction_scope": _scope_from_json(plan.get("reproduction_scope"), plan),
            }
        )
    return project


def _workflow_task_from_json(payload: dict[str, Any]) -> WorkflowTask:
    return WorkflowTask(
        **{
            **payload,
            "stages": [AgentStage(item) for item in payload.get("stages", [])],
            "mode": AutomationMode(payload.get("mode", "manual")),
            "status": WorkflowTaskStatus(payload.get("status", "pending")),
            "checkpoints": [
                WorkflowCheckpoint(**{**item, "stage": AgentStage(item["stage"])})
                for item in payload.get("checkpoints", [])
            ],
        }
    )


def _run_from_json(item: dict[str, Any]) -> ExperimentRun:
    values = dict(item)
    legacy_status = values.pop("status", None)
    values["kind"] = RunKind(values["kind"])
    values["evidence_grade"] = EvidenceGrade(values.get("evidence_grade", "smoke"))
    values["execution_status"] = ExecutionStatus(
        values.get("execution_status", "succeeded" if legacy_status == "passed" else "failed")
    )
    return ExperimentRun(**values)
