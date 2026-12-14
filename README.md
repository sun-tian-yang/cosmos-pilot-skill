# Cosmos Pilot

**A research skill for human–AI collaboration in cosmology**

[中文说明](README.zh-CN.md) · [Research protocol](skills/cosmos-pilot/references/detailed-research-protocol.md) · [Evidence tools](docs/evidence.md) · [Citation](CITATION.cff) · [MIT license](LICENSE)

Cosmos Pilot helps a researcher and a coding agent turn a physical idea into a testable question, reproduce a relevant calculation and adapt it to new observations. The researcher determines the scientific scope and evaluates the interpretation. The agent uses the host's tools to inspect sources, perform agreed calculations and bring the results back for discussion.

The skill works inside a compatible agent such as Codex. You can use it without a separate server or the Python companion. The host provides the model, file access and execution environment.

## Install

Download the [release](https://github.com/sun-tian-yang/cosmos-pilot-skill/releases/latest) or clone this repository. From its root, with Python 3.10 or later, run

```bash
git clone https://github.com/sun-tian-yang/cosmos-pilot-skill.git
cd cosmos-pilot-skill
python scripts/install_skill.py --check
python scripts/install_skill.py
```

The installer copies only [skills/cosmos-pilot](skills/cosmos-pilot) to the skills directory under `CODEX_HOME` (default `~/.codex/skills`). It refuses to overwrite an existing installation. Use `--target PATH` to choose another parent directory. You can also copy the entire `cosmos-pilot` skill folder manually. Keep the manifest, agents and references together.

Start a new session in your research workspace. If needed, restart the host to discover the skill. Try a planning request first.

> Use $cosmos-pilot to plan a comparison of two releases of a distance measurement. Identify changes in observables, sample overlap and covariance. Propose a physical check under a common cosmological model. List any missing sources. Do not run calculations yet.

Provide the actual papers, input files, analysis code and compute budget for your project. Review proposed commands before granting execution access. The optional specialist skills named in the routing guides are separate tools. If absent, use the documented fallback and report any missing capability.

## How a study proceeds

| Research decision | What to retain |
|---|---|
| Formulate a question and choose competing explanations | The source of each idea and the comparison that can distinguish them |
| Reproduce the relevant calculation | Verified inputs, settings, implementation and an agreed physical reference |
| Transfer the method | A test of all planned changes together, after checking definitions and units |
| Diagnose a failed comparison | The last passing calculation, the change under test, the correction and its retest |
| Reassess the interpretation | Results of the full comparison, remaining uncertainty and the researcher's decision |

If a transfer fails at step *n* during diagnosis, preserve earlier passing changes and retest step *n* before moving on. Repeat the complete test after all changes have been introduced. A change in physical assumptions may require revisiting the expected relation with the researcher.

The [cosmology guide](skills/cosmos-pilot/references/cosmology-analysis-cycle.md) covers data acquisition, probe modelling, cosmological modelling, joint analysis, inference and scientific validation. See the [skill entry point](skills/cosmos-pilot/SKILL.md) and [review prompts](skills/cosmos-pilot/test-prompts.json) for the detailed instructions and expected decisions.

## Verify the companion software

The optional [Python package](csrp) records local calculations and checks whether accepted inputs and results are still current. From the repository root run

```bash
python -m unittest discover -s tests -p test_revision_evidence.py -v
```

These ten tests use temporary files and require only the Python standard library. They run without a language model, network connection, GPU or observational data. The [verification guide](docs/evidence.md) maps each check to its purpose and explains how to use the records. The 15 skill prompts are separate qualitative checks for an agent.

## Scope and citation

The host agent follows the research instructions. The Python companion checks evidence recorded through its API. It does not automatically observe conversations, establish physical validity, or run a research project in the background. Scientific calculations require the relevant domain software and data. This release contains the workflow and its software checks. It excludes project-specific observations, model weights, manuscripts and conversations.

Please cite the exact version used. Version 1.4.0 is described in [CITATION.cff](CITATION.cff) and the [changelog](CHANGELOG.md). The MIT license covers the code and skill materials in this repository. External models, datasets and software retain their own terms.
