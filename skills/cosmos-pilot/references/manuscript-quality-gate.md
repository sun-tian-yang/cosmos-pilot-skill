# Manuscript Quality Gate

Use this file when `cosmos-pilot` runs the internal writing-quality gate for a
paper, LaTeX project, long document, figure/table package, or publication
readiness review.

## Intake

Extract before judging or editing:

```text
Manuscript fact base:
- Target journal gradient:
- Main claim:
- Validated results supporting the claim:
- Figures/tables supporting the claim:
- Unvalidated or exploratory results:
- Source files:
- Bib/citation files:
- Build or render command:
- User-approved edit scope:
```

## Read-Only Review First

Default to review mode unless the user explicitly approves edits.

Check:

1. claim-evidence alignment
2. abstract/introduction/result consistency
3. figure/table/caption support for the main claim
4. equation, symbol, and terminology consistency
5. citation coverage and unsupported novelty language
6. LaTeX labels, refs, graphics paths, float placement, and bibliography keys
7. limitations, robustness, and validation status
8. journal-gradient fit and referee-risk framing

## Edit Gate

Do not edit source files until all are true:

- The user approved edits.
- The target files and issue list are identified.
- The edit scope is bounded.
- A verification command or fallback check is available.
- The change does not strengthen unsupported claims.

## Revision Loop

When revising, change only the section, paragraph, figure caption, equation,
or citation item tied to the approved issue. Do not silently rewrite the whole
manuscript. After edits, rerun only the checks affected by the edit plus one
global consistency pass.

## Hard Blocks

- Do not enter manuscript writing when validation failed.
- Do not upgrade a claim to match a target journal.
- Do not invent citations, experiments, figure details, or reviewer preferences.
- Do not hide compile/render failures.
- Do not treat language polish as scientific validation.
