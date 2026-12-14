# Verifying research records

Cosmos Pilot has two independent entry points. A compatible AI agent reads the skill. A Python analysis can explicitly use the companion library to keep a record of commands, input files, decisions and result files. Installing the skill does not install the library. Run the examples and tests below from the top level of the full repository with Python 3.10 or later.

## Create a local record

This example records a proposed comparison. It has no numerical or scientific output.

```python
from pathlib import Path
from csrp import ResearchStore

store = ResearchStore(Path.home() / "cosmos-pilot-work")
project = store.create_project(
    title="Distance conventions",
    objective="Compare the same distance prediction under two documented conventions.",
)
print(project.id, project.state.value)
print(store.project_dir(project.id))
```

Use a new workspace outside a public repository. The store saves local file paths and metadata. Commands, configuration, runtime information and process logs can contain sensitive material. Do not place credentials in commands or records. Review all files before sharing a workspace. Use one writer per workspace.

## Connect a calculation

1. Register and verify the source through `ResearchStore.add_paper` and `verify_paper`. Set the study plan with `set_plan`. Supply distinct reproduction and validation criteria.
2. After researcher approval, use `ExperimentRunner.run` with an explicit argument list, working directory, configuration, data and expected output paths. Only run trusted commands. The runner executes a local subprocess with the caller's permissions and provides no sandbox.
3. Distinguish execution from evaluation. Review the physical comparison externally. Supply its outcome with `assess_run` and a rationale when accepting the reproduction or validation. A registered success flag represents the assessment supplied by the caller. The software cannot judge a physical model from the flag.
4. Link a claim to its accepted result files. When assessing readiness the store rechecks recorded file hashes and the accepted runs behind the claim. Retain the original files needed for verification.
5. When a researcher corrects an assumption, call `reopen_project` with a stage and rationale. This conservatively flags affected stages and claims for another review. The original records remain accessible. The review scope is stage-based, so it can include unrelated runs at the same stage. Detailed physical dependencies still require researcher judgement.

For complete method calls, see [the setup fixture](../tests/test_csrp.py) and [the tests](../tests/test_revision_evidence.py). They use fabricated files only in a temporary test directory. The production flag in the fixture exercises checks that apply to registered production runs. It confers no scientific status on those files.

## Ten revision tests

```bash
python -m unittest discover -s tests -p test_revision_evidence.py -v
```

A successful run reports ten tests and ends with `OK`. Each run creates and cleans up temporary files. No model calls or experimental training are required.

| Test condition | Expected behaviour |
|---|---|
| Accepted evidence remains current | A validated claim can support manuscript readiness |
| A file is manually marked eligible | Eligibility alone cannot substitute for an accepted validation run |
| A result changes after acceptance | A new validated claim using that result is rejected |
| An input changes after claim acceptance | Manuscript readiness is blocked |
| A reassessment fails | The old acceptance cannot establish readiness |
| A verified local source changes | The affected result must be reviewed |
| A run started before a correction finishes later | The earlier run cannot bypass the correction |
| The researcher reopens validation | History is preserved and the claim requires revalidation |
| The corrected run passes and is accepted | New evidence can restore readiness |
| The study plan changes | The project returns to the plan stage and reproduction must be revisited |

The [models](../csrp/models.py) and [runner](../csrp/runner.py) preserve the original record formats and execution logic. The [store](../csrp/store.py) retains the original revision and acceptance checks. Interface-specific draft handling and unrelated server operations have been omitted. The [ten tests](../tests/test_revision_evidence.py) retain their original assertions. These checks establish software behaviour only. The stepwise diagnosis in the research protocol is followed by the researcher and agent and requires study-specific checks.
