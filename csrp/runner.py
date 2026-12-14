from __future__ import annotations

import json
import os
import platform
import subprocess
import sys
from pathlib import Path
from uuid import uuid4

from .models import (
    EvidenceGrade,
    ExecutionStatus,
    ExperimentRun,
    PaperRole,
    ProjectState,
    RunKind,
    VerificationStatus,
    utc_now,
)
from .store import ResearchStore, require_item, sha256_file, validate_scientific_run


class ExperimentRunner:
    def __init__(self, store: ResearchStore):
        self.store = store

    def run(
        self,
        project_id: str,
        kind: RunKind,
        command: list[str],
        cwd: str | Path | None = None,
        evidence_grade: EvidenceGrade = EvidenceGrade.SMOKE,
        config_paths: list[str | Path] | None = None,
        data_paths: list[str | Path] | None = None,
        result_paths: list[str | Path] | None = None,
        metadata: dict | None = None,
        timeout: float | None = None,
    ) -> ExperimentRun:
        if not command:
            raise ValueError("Experiment command cannot be empty.")
        project = self.store.load(project_id)
        self._check_run_state(project.state, kind)
        config_paths = config_paths or []
        data_paths = data_paths or []
        result_paths = result_paths or []
        if evidence_grade == EvidenceGrade.PRODUCTION and (not config_paths or not data_paths or not result_paths):
            raise ValueError("Production runs require config, data, and expected result paths.")

        resolved_cwd = Path(cwd or Path.cwd()).resolve()
        if not resolved_cwd.is_dir():
            raise ValueError(f"Run working directory does not exist: {resolved_cwd}")
        config_ids = self._register_inputs(project_id, [resolved_cwd / Path(p) for p in config_paths], "config", "run configuration")
        data_ids = self._register_inputs(project_id, [resolved_cwd / Path(p) for p in data_paths], "dataset", "run input data")
        previous_results = {}
        for result_path in result_paths:
            candidate = (resolved_cwd / Path(result_path)).resolve()
            if candidate.is_file():
                stat = candidate.stat()
                previous_results[candidate] = (stat.st_mtime_ns, stat.st_size)

        # Input registration updates the project on disk; refresh before the
        # state transition so those artifact records are not overwritten.
        project = self.store.load(project_id)

        run_id = f"run-{uuid4().hex[:8]}"
        run_dir = self.store.project_dir(project_id) / "runs" / run_id
        run_dir.mkdir(parents=True, exist_ok=True)
        stdout_path = run_dir / "stdout.txt"
        stderr_path = run_dir / "stderr.txt"
        manifest_path = run_dir / "manifest.json"
        started = utc_now()
        run_metadata = {**environment_metadata(resolved_cwd), **(metadata or {})}

        if kind == RunKind.REPRODUCTION and project.state == ProjectState.REPRODUCTION_APPROVED:
            project.transition(ProjectState.REPRODUCTION_RUNNING, "Started a reproduction command.", actor="runner")
            self.store.save(project)
        elif kind == RunKind.INNOVATION and project.state == ProjectState.INNOVATION_APPROVED:
            project.transition(ProjectState.INNOVATION_RUNNING, "Started an innovation command.", actor="runner")
            self.store.save(project)
        elif kind == RunKind.VALIDATION and project.state == ProjectState.VALIDATION_APPROVED:
            project.transition(ProjectState.VALIDATION_RUNNING, "Started a validation command.", actor="runner")
            self.store.save(project)

        execution_status = ExecutionStatus.FAILED
        return_code: int | None = None
        stdout = ""
        stderr = ""
        try:
            completed = subprocess.run(
                command,
                cwd=resolved_cwd,
                text=True,
                capture_output=True,
                check=False,
                timeout=timeout,
            )
            stdout = completed.stdout
            stderr = completed.stderr
            return_code = completed.returncode
            execution_status = (
                ExecutionStatus.SUCCEEDED if completed.returncode == 0 else ExecutionStatus.FAILED
            )
        except subprocess.TimeoutExpired as error:
            stdout = decode_timeout_output(error.stdout)
            stderr = decode_timeout_output(error.stderr) + f"\nCommand timed out after {timeout} seconds.\n"
            run_metadata["timeout_seconds"] = timeout
        except OSError as error:
            stderr = f"Failed to start command: {error}\n"

        stdout_path.write_text(stdout, encoding="utf-8")
        stderr_path.write_text(stderr, encoding="utf-8")
        result_ids: list[str] = []
        if execution_status == ExecutionStatus.SUCCEEDED:
            try:
                for candidate, old_identity in previous_results.items():
                    if candidate.is_file():
                        stat = candidate.stat()
                        if (stat.st_mtime_ns, stat.st_size) == old_identity:
                            raise ValueError(f"Expected result was not updated by this run: {candidate}")
                result_ids = self._register_outputs(project_id, result_paths, resolved_cwd)
            except ValueError as error:
                execution_status = ExecutionStatus.FAILED
                stderr += f"\nArtifact registration failed: {error}\n"
                stderr_path.write_text(stderr, encoding="utf-8")
                run_metadata["artifact_registration_error"] = str(error)

        run = ExperimentRun(
            id=run_id,
            kind=kind,
            evidence_grade=evidence_grade,
            command=command,
            execution_status=execution_status,
            started_at_utc=started,
            finished_at_utc=utc_now(),
            return_code=return_code,
            cwd=str(resolved_cwd),
            stdout_path=str(stdout_path.resolve()),
            stderr_path=str(stderr_path.resolve()),
            manifest_path=str(manifest_path.resolve()),
            config_artifact_ids=config_ids,
            data_artifact_ids=data_ids,
            result_artifact_ids=result_ids,
            metadata=run_metadata,
        )
        manifest_path.write_text(json.dumps(run.__dict__, indent=2, default=str, sort_keys=True) + "\n", encoding="utf-8")
        project = self.store.load(project_id)
        project.runs.append(run)
        self.store.save(project)
        return run

    def assess_run(self, project_id: str, run_id: str, criterion_results: dict[str, str]) -> ExperimentRun:
        project = self.store.load(project_id)
        run = require_item(project.runs, run_id, "run")
        if run.execution_status != ExecutionStatus.SUCCEEDED:
            raise ValueError("Only a successfully executed run can be assessed.")
        if project.plan is None:
            raise ValueError("A research plan is required before assessing a run.")
        criteria = (
            project.plan.reproduction_criteria
            if run.kind == RunKind.REPRODUCTION
            else project.plan.validation_criteria
        )
        known_ids = {criterion.id for criterion in criteria}
        unknown = set(criterion_results) - known_ids
        if unknown:
            raise ValueError(f"Unknown criterion IDs: {sorted(unknown)}")
        invalid = {value for value in criterion_results.values() if value not in {"passed", "failed", "blocked"}}
        if invalid:
            raise ValueError(f"Invalid criterion results: {sorted(invalid)}")
        run.criterion_results.update(criterion_results)
        self.store.save(project)
        self._rewrite_manifest(run)
        return run

    def accept_reproduction(self, project_id: str, run_id: str, rationale: str) -> None:
        if not rationale.strip():
            raise ValueError("A scientific acceptance rationale is required.")
        project = self.store.load(project_id)
        if project.state != ProjectState.REPRODUCTION_RUNNING:
            raise ValueError("Reproduction acceptance requires a reproduction-running project.")
        run = require_item(project.runs, run_id, "run")
        self._check_publication_run(project, run, RunKind.REPRODUCTION)
        if not all(
            paper.verification_status == VerificationStatus.CONTENT_VERIFIED
            for paper in project.papers
            if paper.role == PaperRole.MAIN
        ):
            raise ValueError("Every main paper must be content-verified before reproduction acceptance.")
        project.transition(ProjectState.REPRODUCTION_PASSED, rationale)
        run.accepted_at_utc = utc_now()
        run.acceptance_rationale = rationale
        self.store.save(project)
        self._rewrite_manifest(run)

    def accept_validation(self, project_id: str, run_id: str, rationale: str) -> None:
        if not rationale.strip():
            raise ValueError("A scientific acceptance rationale is required.")
        project = self.store.load(project_id)
        if project.state != ProjectState.VALIDATION_RUNNING:
            raise ValueError("Validation acceptance requires a validation-running project.")
        run = require_item(project.runs, run_id, "run")
        self._check_publication_run(project, run, RunKind.VALIDATION)
        project.transition(ProjectState.VALIDATION_PASSED, rationale)
        run.accepted_at_utc = utc_now()
        run.acceptance_rationale = rationale
        self.store.save(project)
        self._rewrite_manifest(run)

    def _check_publication_run(self, project, run: ExperimentRun, expected_kind: RunKind) -> None:
        validate_scientific_run(project, run, expected_kind)

    def _register_inputs(self, project_id: str, paths: list[str | Path], kind: str, description: str) -> list[str]:
        ids: list[str] = []
        for path in paths:
            resolved = Path(path).resolve()
            if not resolved.is_file():
                raise ValueError(f"Run input does not exist: {resolved}")
            artifact = self.store.add_artifact(
                project_id,
                kind,
                resolved,
                description,
                "experiment runner",
                evidence_eligible=True,
            )
            ids.append(artifact.id)
        return ids

    def _register_outputs(self, project_id: str, paths: list[str | Path], cwd: Path) -> list[str]:
        ids: list[str] = []
        for path in paths:
            candidate = Path(path)
            resolved = (cwd / candidate).resolve() if not candidate.is_absolute() else candidate.resolve()
            if not resolved.is_file():
                raise ValueError(f"Expected result file was not produced: {resolved}")
            artifact = self.store.add_artifact(
                project_id,
                "result",
                resolved,
                "experiment result",
                "experiment runner",
                evidence_eligible=True,
            )
            ids.append(artifact.id)
        return ids

    @staticmethod
    def _check_run_state(state: ProjectState, kind: RunKind) -> None:
        allowed = {
            RunKind.REPRODUCTION: {ProjectState.REPRODUCTION_APPROVED, ProjectState.REPRODUCTION_RUNNING},
            RunKind.INNOVATION: {ProjectState.INNOVATION_APPROVED, ProjectState.INNOVATION_RUNNING},
            RunKind.VALIDATION: {ProjectState.VALIDATION_APPROVED, ProjectState.VALIDATION_RUNNING},
            RunKind.SMOKE: set(ProjectState),
        }
        if state not in allowed[kind]:
            raise ValueError(f"A {kind.value} run is not allowed while the project is in state {state.value}.")

    @staticmethod
    def _rewrite_manifest(run: ExperimentRun) -> None:
        if run.manifest_path:
            Path(run.manifest_path).write_text(
                json.dumps(run.__dict__, indent=2, default=str, sort_keys=True) + "\n",
                encoding="utf-8",
            )


def environment_metadata(cwd: Path) -> dict:
    metadata = {
        "platform": platform.platform(),
        "hostname": platform.node(),
        "python": sys.version,
        "python_executable": sys.executable,
        "cwd": str(cwd),
        "selected_environment": {
            key: os.environ[key]
            for key in ("CONDA_DEFAULT_ENV", "VIRTUAL_ENV", "CUDA_VISIBLE_DEVICES", "OMP_NUM_THREADS")
            if key in os.environ
        },
    }
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=cwd,
            text=True,
            capture_output=True,
            check=False,
            timeout=5,
        )
        if commit.returncode == 0:
            metadata["git_commit"] = commit.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return metadata


def decode_timeout_output(value) -> str:
    if value is None:
        return ""
    return value.decode("utf-8", errors="replace") if isinstance(value, bytes) else str(value)
