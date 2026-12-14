"""Fixture support for the revision checks. No observations are used."""
from pathlib import Path

from csrp.models import AcceptanceCriterion, PaperRole, VerificationStatus
from csrp.store import ResearchStore


def criteria(prefix: str, paper_id: str) -> list[AcceptanceCriterion]:
    return [
        AcceptanceCriterion(
            id=f"{prefix}-1",
            description=f"{prefix} fixture criterion",
            source_paper_id=paper_id,
            metric="fixture metric",
            target="fixture target",
            tolerance="fixture tolerance",
        )
    ]


def prepared_project(store: ResearchStore, root: Path):
    paper_file = root / "main-paper.txt"
    paper_file.write_text("unit-test fixture, not scientific evidence", encoding="utf-8")
    project = store.create_project("DESI gate test", "Exercise research workflow gates.")
    paper = store.add_paper(
        project.id,
        "Verified main fixture",
        PaperRole.MAIN,
        "https://arxiv.org/abs/2404.03002",
        verification_status=VerificationStatus.CONTENT_VERIFIED,
        local_path=paper_file,
    )
    store.set_plan(
        project.id,
        research_question="Can the test fixture exercise the state machine?",
        core_idea="Test only the platform wiring.",
        candidate_claim="The platform gate logic executes as specified.",
        baseline_to_reproduce="A code-level fixture output.",
        source_paper_ids=[paper.id],
        reproduction_criteria=criteria("reproduction", paper.id),
        validation_criteria=criteria("validation", paper.id),
        validation_plan=["Inspect the test fixture artifact."],
        known_limitations=["This is a unit test and has no scientific meaning."],
    )
    return store.load(project.id), paper
