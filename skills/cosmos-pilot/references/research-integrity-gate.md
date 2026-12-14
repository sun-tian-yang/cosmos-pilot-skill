# Research Integrity Gate

Use this gate for every consequential research decision: project planning, code
implementation, dataset ingestion, RAG/library construction, result
interpretation, PPT claims, manuscript-readiness, or journal routing.

This gate imports the useful discipline of `academic-research-suite` without
turning Cosmos Pilot into a long report writer.

## Core Rule

Do not let a scientific claim move faster than its evidence chain.

Before proposing a model, running a long job, making a PPT claim, or entering
writing mode, produce a compact evidence ledger:

```text
Evidence ledger:
- Claim or decision:
- Supporting source(s):
- Source type: user artifact / official data release / published paper / arXiv preprint / benchmark / theory / assumption
- Verification status: verified / partially verified / unverified
- Validation object:
- Contradictory evidence or tension:
- Residual risk:
```

## Source Discipline

- Prefer user-provided artifacts, official survey/likelihood releases, published
  papers, public benchmarks, and reproducible code/data over memory.
- arXiv papers are useful for RAG and idea generation, but mark them as
  preprints unless a journal reference is verified.
- Never invent references, datasets, likelihood names, or article conclusions.
- If a paper is used as evidence, preserve at least one stable locator:
  arXiv URL, DOI, official collaboration page, or data-release URL.
- If sources disagree, report the disagreement before selecting a path.

## Reproducible Search / RAG Database

When building a paper database or RAG corpus:

1. Save PDF/source files separately from extracted text.
2. Save machine-readable metadata: title, authors, year/date, arXiv ID/DOI,
   source URL, query theme, and build time.
3. Save the search strategy or seed IDs so the corpus can be rebuilt.
4. Keep an English directory/file naming scheme for cross-platform stability.
5. Write a short Chinese README explaining scope, contents, and usage.
6. Do not treat retrieval hits as final evidence; retrieval only supplies
   candidate mechanisms, priors, and references for later validation.

## Validation Before Scale-Up

Block scale-up when any of these are unresolved:

- no validation object or baseline benchmark;
- dataset provenance or covariance is unclear;
- likelihood implementation is not checked against official or trusted results;
- baseline LCDM/CPL or other reference model cannot be reproduced within the
  expected tolerance;
- the result depends on a single fragile prompt/model response;
- plots exist but intermediate logs, parameters, or chi-square components are
  missing.

## Cosmology-Specific Checks

For CMB/SN/BAO/dark-energy inference:

- Prefer official likelihoods and full covariance where feasible.
- Track probe-level chi-square and normalized chi-square so large datasets do
  not hide smaller-probe failures.
- Separate high-redshift and low-redshift constraints when discussing H0/S8
  tension.
- Require LCDM and a mainstream comparison model such as CPL as sanity
  baselines before claiming improvement.
- For LLM-proposed w(z), require physical motivation, parameter values,
  redshift domain, pathologies, and relation to known model families or papers.

## Output Requirement

When this gate materially affects the task, include one short line:

```text
Research integrity gate: passed / partial / blocked, because ...
```

If blocked, the next action must be a source, data, likelihood, benchmark, or
validation repair step, not a narrative or presentation step.
