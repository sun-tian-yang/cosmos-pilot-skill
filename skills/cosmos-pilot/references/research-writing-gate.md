# Research-to-Paper Writing Gate

This gate starts only after the scientific validation gate passes. A smoke
test, interface check, pilot, toy subset, or agent proposal may guide the work,
but cannot support an abstract number, main-text claim, main figure, or paper
table.

This contract distills the local `cosmos-pilot` writing-quality gate,
`academic-research-suite` academic-pipeline checkpoints, and
`research-writing` scientific-paper standards. They remain specialist resources
under the pilot; this file defines the project-level acceptance contract.

## Entry criteria

Before drafting Results or an abstract, record:

- the exact research question and candidate claim;
- the production dataset or a justified evaluation subset;
- source locators and SHA-256 hashes for code, data, configs, checkpoints,
  seeds/splits, logs, and result tables;
- an external validation object (paper, benchmark, trusted release, or theory
  limit);
- probe-level diagnostics and uncertainty/calibration checks appropriate to the
  domain;
- unresolved blockers and a limitations plan.

If any item is missing, remain in planning/validation and do not write a
paper-level result.

## Writing sequence

1. Build a claim-evidence ledger. Separate verified results, diagnostics,
   hypotheses, and proposed future tests.
2. Freeze the scientific question, baseline models, data release, likelihood,
   priors, and evaluation split before prose is drafted.
3. Draft the title, abstract, and introduction around the physical question;
   do not make the workflow, agent, audit, or software the subject unless the
   paper's contribution is actually methodological.
4. Draft Methods with enough detail to reproduce inputs, units, covariance,
   priors, model equations, training/evaluation separation, seeds, and outputs.
5. Draft Results subsection-first: physical question, evidence figure/table,
   quantitative result, interpretation, then limitation.
6. Draft Discussion and Conclusion with bounded physical implications, known
   systematics, and what the data do not establish.
7. Run citation/data/integrity checks, reviewer-style checks, and final package
   QA before claiming submission readiness.

The workflow must pause for user confirmation after the research handoff,
outline, complete draft, pre-review integrity check, reviewer decision, and
final integrity check. A user may ask to continue, but a continue signal does
not waive a mandatory integrity checkpoint. Limit revision loops to the number
agreed in the paper configuration; unresolved issues become explicit
limitations rather than silently disappearing.

## Domain rules for these projects

### GW

Report waveform/noise/PSD assumptions, injection and recovery definitions,
posterior calibration or coverage, time/frequency/SNR overlap controls, and
detector placement. Do not infer a glitch-confusion result from clean fusion
smoke tests. Do not use a substitute glitch generator without an explicit,
source-grounded decision.

### Traditional cosmology

Report dataset releases, covariance ordering, units and `r_d` convention,
SN nuisance/`M` or `H_0` treatment, CC preprocessing, priors, and probe-level
chi-square. Reproduce a baseline such as LCDM before interpreting a symbolic
expression. Treat `Om(z)` as a posterior-derived diagnostic only.

## Final manuscript checklist

- Every numerical claim maps to a production artifact and source record.
- Every citation exists and supports the sentence where it appears.
- Equations, symbols, units, labels, tables, and captions are internally
  consistent.
- Main figures support distinct claims and use manuscript notation.
- Limitations include dataset coverage, model dependence, calibration, and
  unresolved implementation blockers.
- Data/code availability statements describe only material that will actually
  be shared.
- AI assistance is disclosed according to the target journal and author policy;
  the authors retain responsibility for all claims.
- The final LaTeX/DOCX/PDF package is checked for synchronized source,
  bibliography, figures, and build outputs.

The paper itself must not read like an internal audit. Move workflow history,
agent prompts, smoke-test logs, and unresolved engineering notes to a process
record or supplement unless they are part of the stated scientific method.

## Gate output

Return exactly one status: `BLOCKED`, `CONDITIONAL`, or `READY`.

- `BLOCKED`: a core claim lacks publication-grade evidence or source trace.
- `CONDITIONAL`: the evidence is sufficient for a draft, but specified QA or
  robustness items remain before submission.
- `READY`: the manuscript package and all mandatory integrity checks pass.

Never upgrade `BLOCKED` or `CONDITIONAL` based on prose quality alone.
