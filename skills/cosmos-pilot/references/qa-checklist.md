# Cosmos Pilot QA Checklist

Run this checklist before finalizing a project plan, handoff prompt, validation
decision, or paper-readiness judgment.

## Routing QA

- Main scientific domain is stated.
- Hybrid projects name main and auxiliary domains separately.
- Entry type is justified by scientific maturity, not merely by old code.
- Running mode is explicit: human-in-the-loop or autopilot.
- Internal modules are not confused with archived standalone `aps`, `astro`,
  `cosmos`, or `cosmos-writing`.

## Evidence QA

- The project fact base is filled or missing fields are listed.
- Source locators are preserved for papers, data releases, likelihoods, and local artifacts.
- Verification status is stated for central sources and claims.
- Contradictory evidence, probe tension, or source disagreement is reported before a decision.
- At least one validation object is named before formal implementation.
- Unsupported novelty or journal-fit claims are downgraded.
- Assumptions are labeled and not written as facts.

## Validation QA

- Domain-specific validation checks are listed.
- Preliminary validation is not equated with code execution or figure output.
- For transfer, the reference and the full target's physical test are recorded.
  If it failed, the evidence includes the last passing comparison, the affected
  step and its retest, and the final full result or the unresolved blocker.
  Do not require a diagnostic sequence after a successful initial transfer.
- Scale-up is blocked until small-run outputs are inspectable and benchmarked.
- Paper writing is blocked when the core claim lacks validated support.

## Handoff QA

- Handoff task is bounded.
- Child skill cannot change the main scientific question or target claim.
- Inputs, boundaries, acceptance criteria, and return format are explicit.
- Cosmos Pilot remains responsible for integrating and accepting the result.

## Output QA

- Standard output fields from `references/output-templates.md` are present.
- Risks include scientific, validation, code/data, and journal-route risks when relevant.
- User裁决事项 are actionable and not padded with low-value questions.
