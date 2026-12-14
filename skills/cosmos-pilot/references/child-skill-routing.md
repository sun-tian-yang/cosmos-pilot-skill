# Internal / External Routing

Cosmos Pilot keeps main workflow control. Journal routing and writing quality
control are internal modules, not default standalone handoffs.

## Internal Modules

Use the internal journal-router when the task is about mainstream physics,
astronomy, or cosmology journal fit.

APS / Physical Review route:
- PRD, PRL, PRR, PRX, PRX Intelligence
- theoretical physics framing, novelty, referee risk, cover-letter positioning
- gravity, cosmology, particle cosmology, field theory, statistical or computational physics

Astronomy / Astrophysics route:
- ApJ, ApJL, ApJS, AJ, MNRAS, A&A
- observational astrophysics, survey data, catalogs, instruments
- galaxies, stars, weak lensing, CMB/LSS as observational astronomy products

Cosmology / Astroparticle route:
- JCAP, Physics of the Dark Universe, EPJC
- cosmology, astroparticle, dark sector, inflation, neutrinos
- CMB/LSS constraints, MCMC, Boltzmann solvers, N-body, parameter inference

For cross-domain work, identify one primary journal route and one secondary
journal route. Do not hand off to legacy standalone `aps`, `astro`, or
`cosmos` by default.

Use the internal writing-quality gate when the task is about paper, LaTeX, book,
technical report, figure/table, citation, formula, terminology, compile, or
sync quality control. Default to read-only review first, then edit only after
explicit user approval.

## External Skill Capability Scan

Before handoff to an external standalone skill, inspect that skill's `SKILL.md`
and record:

- scope
- expected inputs
- expected outputs
- strengths
- missing pieces or risks
- whether it is appropriate for the current task

External standalone skills normally available:

- `cosmos-arxiv`
- `cosmos-review`
- `cosmos-drawio`
- `aps-figure`
- `cosmos-ppt`

## Literature Routing

Use cosmos-arxiv only for an explicitly requested daily/latest arXiv batch report.
Use literature-review or nature-academic-search for general literature search,
paper-reader for an individual paper, and the applicable writing skill for
citation assessment or correspondence. Check each installed skill's actual scope.

## Figure Routing

Route figure work by figure type and journal axis.

- Use `aps-figure` for APS / Physical Review manuscript data figures, matplotlib or ggplot style updates, PRD/PRL/PRR/PRX/PRX Intelligence visual conventions, low-FPR metric plots, posterior diagnostics, robustness scans, ablation figures, and figure QA where compact referee-readable style matters.
- Use `cosmos-drawio` for editable mechanism diagrams, physics schematics, architecture diagrams, and draw.io figure sets.
- Use `nature-figure` only when the user explicitly asks for Nature-family, Science/Cell-style, or broad high-impact visual language.
- For an APS manuscript with both schematic and data plots, use `cosmos-drawio` for the schematic and `aps-figure` for quantitative plots, then let Cosmos Pilot check consistency across the figure set.
- Do not let a figure specialist change the central claim, journal route, validation gate, or project fact base.

## Handoff Prompt Template

```text
Use $<child-skill> for a bounded subtask under Cosmos Pilot supervision.

Task:
<exact subtask>

Project context:
<scientific question, current maturity, target, constraints>

Inputs:
<files, claims, results, journal candidates, code/data paths>

Boundaries:
<what not to decide, what not to change, assumptions to avoid>

Required output:
<specific table/list/text format>

Acceptance criteria:
<what Cosmos Pilot will check before integrating the result>

Return to Cosmos Pilot:
Summarize findings, confidence, unresolved risks, and recommended next action.
```

## Fallback Mechanism

If a child skill is unavailable, too narrow, stale, or vague:

1. State why handoff is unsafe.
2. Execute the relevant subprocess directly.
3. Use the same output and acceptance criteria that a child skill would have used.
4. Mark residual risk explicitly.
