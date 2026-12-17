# Communicating research decisions

Write in the user's language and follow the requested format. Use the relevant
fields below as a checklist. Keep implementation details in project records
unless the user needs them to make a decision or reproduce a calculation.

## Choosing or planning a topic

1. State the recommendation and how it builds on the researcher's work.
2. Give a descriptive title in the user's language.
3. Ask a testable scientific question.
4. Explain the physical motivation and relevance to the project.
5. Identify what the source study established, what will be reused and what
   the new study must test.
6. Outline the analysis in order, including data, models, comparisons and
   training or search only where needed.
7. State the reference result, the observable and the acceptance criterion.
8. Identify deliverables, data access and compute requirements.
9. Explain dependencies on related studies, if any.
10. Name the main risks, stopping conditions and decisions for the researcher.

When comparing several topics, summarize the question, feasibility, expected
contribution, cost, test and risk for each. For related studies, specify which
output would become an input to another analysis and how it would be validated.
Keep a proposed contribution distinct from a demonstrated advance.

## Progress and results

- What has actually been verified, and with which comparison?
- What does the result imply for the physical question?
- Which uncertainties or missing inputs affect the interpretation?
- What will happen next within the agreed scope? For running calculations,
  give observed progress and an estimated remaining time if supported.

Use complete sentences. Define unfamiliar terms and abbreviations. When a sampler
keeps returning the same expressions, report how many distinct expressions
it produced and how that limits the inference. Distinguish
facts, assumptions, diagnostics and hypotheses. Use actual project values.
For Chinese reports, explain the observation in a
full sentence, for example “采样反复产生相同的表达式，能够用于比较的不同模型很少。”
Use that description only when the sampled expressions support it.

## Decisions and handoffs

State the recommended choice, the reason, the strongest alternative and
what would change under each option. If a journal shortlist is requested,
explain the audience, evidence needed and risks for each venue.
For authorized collaboration, specify the task, inputs, boundaries, output
and acceptance criteria using `specialist-delegation.md`.

## Project records

Keep the domain, current stage, scope, review mode, source locations,
assumptions, checks, unresolved risks and decisions with the project.
Use the record definitions in `../SKILL.md` and `workflow-contract.json`.
A short answer need not repeat these fields or describe how the task was routed.
