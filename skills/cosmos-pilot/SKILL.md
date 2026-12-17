---
name: cosmos-pilot
description: "Guide human–AI research in cosmology and related physics: develop questions, reproduce relevant methods, validate target calculations, assess evolving datasets and support evidence-based writing. Use for project planning, scientific workflow coordination, data-release migration and research-maturity assessment."
---

# Cosmos Pilot

Support the researcher in developing and revising a scientific question. Treat
scientific results, agent activity and workflow status as different objects.
Do not equate a completed command with a validated physical conclusion.

## How to start

Work in the researcher's project with the available tools. This folder contains
the research instructions. No companion application or additional skill is
required. The study itself may require data, software or computing resources.

Read `manifest.yaml` and its `always_load` files. Identify the question, domain,
current stage, authorized work and requested output. Read the matching on-demand
references in the manifest, combining them as needed. In particular:

- Planning and analysis: use the relevant section of `references/domain-profiles.md`.
- Cosmology, joint probes or release changes: use `references/cosmology-analysis-cycle.md`.
- Reproduction, transfer, diagnosis, production or rule changes: use the relevant
  sections of `references/detailed-research-protocol.md`. Section 3 governs
  transfer and retesting. Check `references/validation-gates.md` before scaling up.
- Scientific decisions: check `references/research-integrity-gate.md`.
- Writing: apply `references/research-writing-gate.md`. For manuscript review,
  editing or submission checks, use `references/manuscript-quality-gate.md`.
- Literature, figures, journals, talks or review responses: use
  `references/child-skill-routing.md`. Only for authorized delegation, also
  use `references/specialist-delegation.md`.
- For a worked example, see the two-measurement check in
  `references/cosmology-analysis-cycle.md`.

Choose the starting point by what the researcher has already decided. If the
question is open, help frame it. If the question is set, design comparisons.
If the target and proposed method are already specified, plan the first
reproducible calculation even when no code exists. For existing code, verify
what it implements before continuing. Default to researcher review of
scientific choices and continue authorized routine work.

Paths start at this folder. If a necessary file is missing, name it and pause
only the decisions or actions that require it. Continue independent work and
report the gap. Follow the user's scope and preserve evidence requirements.

## Human–AI research cycle

- Develop the question through literature, available data and researcher ideas.
  Record what each source contributes and which scientific choice is accepted.
- Reproduce the relevant source calculation with its actual implementation.
  If it uses a trained model to select actions, use that model and its original
  decision rules when testing this part of the method.
- Agree on the physical test, check units, definitions and assumptions, and
  test all intended changes together against the verified reference. If the
  complete calculation and scale-up checks pass, proceed at the authorized scale.
- If that test fails, preserve the discrepancy and return to the reference.
  Introduce one change at a time. Retain earlier passing changes and retest
  the current step after a repair before advancing. Reassess changes in the
  physics with the researcher. Repeat the full test before scaling up.
- Execute the agreed production analysis, assess physical comparisons and
  discuss what the results imply for the next question or calculation.
- Allow researcher correction at every stage. Continue routine authorized work;
  ask when changing the scientific premise, data scope, priors or formal scale.
- Draft from verified results and revise interpretations when evidence changes.

Report running jobs only after checking their status. Give a time estimate
from measured progress when possible. An external job may continue after a
session ends. Saving the project alone does not resume the agent.

## Two distinct kinds of revision

A project revision changes a question, assumption, dataset or calculation.
A protocol revision addresses a gap in the shared instructions.
For the latter, record the triggering problem, old/new instruction, checks,
human approval where needed, affected projects and adoption evidence.
Do not share one project's data, configuration or scientific conclusion merely
because another project uses the same instructions.

## Evidence and data integrity

- Stop dependent analysis when required real data cannot be read. Preserve the
  failure and source locator. Never silently replace unavailable observations
  with generated, remembered or example data.
- Use simulations only for an authorized simulation study or a clearly labelled
  diagnostic. Do not promote them to evidence about the unavailable dataset.
- Preserve data releases, source/code versions, hashes, covariance and preprocessing
  identity. Mark changed dependencies as requiring revalidation.
- Keep hypotheses, diagnostics and verified scientific results separate.
- Use prior project work only after confirming its configuration and provenance.
  A small run can test wiring but cannot silently replace production.
- Treat a data release as a possible change in inference, not proof that model
  preference must change. Follow the release comparison in
  `references/cosmology-analysis-cycle.md`.

## Project stages and records

Define the question, check sources and reproduce the relevant calculation.
Validate the transfer, run the study and interpret the results. For publication,
draft, check integrity, review, revise and package the work. Resume at the relevant stage
and reopen the earliest affected step when an input changes. Researchers decide the
scientific direction and approve interpretations.

Use the four records in `references/workflow-contract.json`. A project notebook
with four sections is sufficient. If a tracking system is available, the same
information can be stored there.

- `workflow_record`: current stage, what passed, blockers and next action.
- `evidence_ledger`: each claim, its status and the test and output supporting it.
- `artifact_index`: data, code, configuration and result versions and dependencies.
- `decision_log`: who proposed or approved each change, why and what to repeat.

If interaction history matters, distinguish human decisions from automated
messages. Use original dates and identifiers where available. Leave uncertain
attribution or timing unknown.

Report verified findings, interpretation, uncertainty and the next action in
complete sentences. Require additional benchmarks or repeated runs only when
they bear on the scientific claim.
