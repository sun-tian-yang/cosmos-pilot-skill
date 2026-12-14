# Project Fact Base

Use this file whenever `cosmos-pilot` evaluates a research idea, project plan,
validation result, journal route, or handoff.

## Fact Base Fields

Before making a consequential recommendation, extract:

```text
Project fact base:
- User-stated goal:
- Scientific claim or candidate claim:
- Domain evidence:
- Available code/data:
- Available literature or benchmark:
- Source locator(s): arXiv / DOI / official release / local path / URL
- Source verification status:
- Validation object:
- Current result status:
- Contradictory evidence or known tension:
- Target journal constraints:
- Explicit user preferences:
- Assumptions made by Cosmos Pilot:
- Unknowns that affect the decision:
```

## Source Hierarchy

Use evidence in this order:

1. User-provided files, code, data, manuscript text, figures, logs, and notes.
2. Published papers, public benchmarks, official survey/instrument releases,
   or trusted third-party results.
3. Domain theory and limiting cases.
4. Conservative assumptions explicitly labeled as assumptions.

Do not let lower-level assumptions override higher-level evidence. If sources
conflict, report the conflict and stop at the relevant checkpoint in
human-in-the-loop mode.

## Claim Grounding Rules

- Every central claim must map to evidence, a validation object, or an explicit
  future test.
- Every journal recommendation must map to result strength, reader fit, and
  missing upgrades.
- Every code implementation recommendation must map to a validation target.
- Every handoff must preserve the fact base and return unresolved risks.

If the fact base cannot be filled, output a minimal resource inventory and the
smallest next action rather than a full research plan.
