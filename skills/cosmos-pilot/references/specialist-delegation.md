# Specialist Delegation

Use this file when `cosmos-pilot` should delegate a bounded detail task to a
mature general academic skill while preserving Cosmos Pilot as the project
controller and domain-validation owner.

## Core Rule

Cosmos Pilot owns:

- scientific domain judgment
- project maturity and entry type
- validation gates
- journal gradient
- claim calibration
- final acceptance of delegated output

Specialist skills own bounded execution details only. They do not decide the
main scientific question, validation target, final claim, or journal route.

## Do Not Reassign Cosmos arXiv

Do not use `cosmos-arxiv` as a generic paper reader.

`cosmos-arxiv` is reserved for:

- daily or periodic arXiv screening
- relevance grouping within an explicitly requested arXiv daily/latest-batch report
- compact handoff summaries back to `cosmos-pilot`

For full paper reading, use `paper-reader` or `nature-reader` when available.
For multi-paper synthesis, use `literature-review`.

## Specialist Routing Table

| Detail task | Preferred specialist | Cosmos Pilot acceptance gate |
|---|---|---|
| Full single-paper reading, figure/table extraction, method summary | `paper-reader`; `nature-reader` if a full bilingual/figure-aware reader is needed | Source anchors preserved; domain relevance stated; no project claim invented |
| Multi-paper related work, research map, gap comparison | `literature-review` | Gaps tied to GW/21cm/Traditional domain profile and validation target |
| Result tables, ablations, metrics, robustness, uncertainty | `experiment-analysis` | Claim-evidence table matches domain validation gate; no overclaiming |
| Manuscript prose, abstract, intro, discussion, cover letter wording | `research-writing`; `nature-writing` only when broad-audience/Nature-style framing is explicitly wanted | Claim strength matches validated evidence and target journal gradient |
| LaTeX, equations, labels, refs, compile issues | `latex-helper` | No scientific meaning changed; response/manuscript anchors preserved |
| Academic talks and paper reports | `academic-presentation` or `nature-paper2ppt`; `cosmos-ppt` for cosmos-specific story control | Slide claims trace to paper/result evidence; no speaker notes on slides |
| Scientific figures and diagrams | `aps-figure` for APS/Physical Review quantitative manuscript figures; `cosmos-drawio` for editable schematics; optionally `nature-figure`, `drawio-skill`, or `gpt-image-2-style-library` only when the requested visual style requires them | Label lock, physical meaning, target-journal style, grayscale robustness, and editable-vector requirements pass |
| Reviewer-response support | `cosmos-review` remains primary; it may call `experiment-analysis`, `research-writing`, or `latex-helper` internally | User's response template, comment classes, and manuscript-sync gates preserved |

## Handoff Contract

Every specialist handoff must include:

```text
Specialist:
Task:
Inputs:
Cosmos context:
- domain:
- project fact base:
- validation gate:
- journal gradient:
Boundaries:
- what the specialist must not decide:
Required output:
Acceptance criteria:
Return risks:
```

If the specialist output lacks sources, evidence, assumptions, or risk status,
do not integrate it. Ask for the missing chain or run a bounded fallback.

## Case Feedback Loop

When a real paper, rebuttal, accepted manuscript, or repeated user preference
reveals a stable pattern, record it through `references/case-memory.md` rather
than rewriting the whole skill. Case material should improve routing and
acceptance gates without weakening validation standards.
