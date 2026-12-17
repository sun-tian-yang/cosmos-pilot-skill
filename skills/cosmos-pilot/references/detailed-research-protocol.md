# Detailed research protocol

## Contents
1. Research lifecycle and authority
2. Source audit and reproduction
3. Initial transfer and stepwise diagnosis
4. Production and scientific interpretation
5. Human corrections and shared rules
6. Reporting and delivery

## 1. Research lifecycle and authority
Use the project stages and four records defined in `../SKILL.md` and
`workflow-contract.json`. Keep project progress separate from evidence
for a particular scientific claim.
Checkpoints are recording/reporting points, not automatic requests for renewed
permission. Continue within explicit authorization. A failed transfer blocks
scale-up while authorized diagnosis proceeds. Pause dependent work for a new
scientific choice, unavailable evidence or a scope/resource expansion.
A user-requested human-review mode may require additional decision checkpoints.

## 2. Source audit and reproduction
Identify the scientific question before reusing code. Register the exact source
paper, code revision, data release, environment, inputs/units, likelihood, priors,
training configuration and comparison object. Verify against a source result,
trusted benchmark or physical limiting case before scale-up.
For trained models, check the architecture, objective, preprocessing and how
saved weights are loaded. Check the optimizer when reproducing training.
If a model learns which operation to choose next, reproduce the trained
selection rule, the allowed operations and the evaluation function. A random
generator can check data flow but cannot reproduce a trained sampler.
Reproduce the minimum relevant calculation, preserving its method identity.
Expensive source corpora or trained models may be reused only after identity,
configuration and representative outputs have been checked. A smoke test does
not establish scientific performance or replace the intended production scale.

## 3. Initial transfer and stepwise diagnosis

### Initial transfer
Preserve the reproduced source as a reference. Before testing, record the
intended changes, the physical relation expected to hold, the comparison and
its source-backed acceptance criterion. Check data identity, definitions,
units, conventions, assumptions and required domain controls. Missing inputs
or incompatible definitions block the affected calculation until resolved.

Apply all agreed changes together and test the complete target calculation.
This is a validation run within the approved resources. If it passes and the
expansion criteria are met, continue the authorized production plan directly.
Skip the diagnostic sequence on success. Keep separately requested controls
and study-specific prerequisites, including explicit staged tests.

### Diagnosis after a failed test
Keep the failed configuration, inputs, output and discrepancy. Return to the
verified reference. Select an order suited to the physical dependencies and
introduce one change per step, retaining all earlier passing changes. Compare
each intermediate result with the last passing calculation, holding everything
else fixed. Use a check valid for that intermediate configuration.

At the first discrepancy at step n, examine the current change and its
interaction with earlier changes. A failed check is a clue, not proof of cause.

- For an implementation error, correct and **retest step n** against the same
  criterion. Continue to step n+1 only after n passes. If the same discrepancy
  persists, investigate a new explanation or report the blocker. Do not repeat
  an unchanged run without a reason.
- For a genuine change in physics, discuss the expected relation with the
  researcher. Document any agreed revision and repeat the affected checks.
  Never relax the tolerance merely to recover agreement with the source.
- If a valid intermediate calculation cannot be defined, retain the last
  passing comparison and state which effects remain inseparable.

After all changes are present, repeat the full target test, including any
previously failed comparison. If the combined result still fails, investigate
interactions and execution differences. Keep production blocked even if each
intermediate test passed. If it passes, apply the normal expansion criteria.

Use the project's existing records for the reference, initial test, diagnostic
steps if needed, and final decision. Link each attempt to its configuration,
fixed assumptions, changed inputs, criterion, observed result and next action.
Keep failed attempts separate from passing reruns. A successful command alone
cannot establish a passing physical test.

### Checks for locating a discrepancy
Use the following checks where applicable:
- actual entry point, imports, environment, trained model and saved weights;
- action/operator arity, parser and constant indices, legal-state masks and
  termination where relevant;
- known-expression/simulator limits, finite values, domain and units;
- observable mapping, residuals, covariance and probe-level likelihoods;
- priors/shared parameters, normalization and weight/reward calculation;
- only then training length, batch size, exploration and resource limits.

Use fixed-parameter and single-probe controls where they isolate the failure.
For heteroscedastic/correlated Gaussian data, use a source-grounded covariance
likelihood with stable solves and the appropriate normalization. Verify scalar,
diagonal and correlated limits against independent calculations before joint use.
Model-noise parameters must not silently replace observational errors.
Do not alter likelihood floors, temperatures or priors just to improve a
diagnostic. A proposed repair must preserve the stated target or receive
approval as a changed scientific model.

## 4. Production and scientific interpretation
Freeze source-backed parameter ranges, priors, splits, file counts, samples per
file, total scale, metadata and checkpoint/restart strategy. Do not silently
substitute a reduced run. After the relevant checks pass, execute an already
authorized full production plan without another redundant confirmation.
Require domain-specific inference checks. GW examples include waveform support,
noise/PSD/SNR, detector response, injection recovery, calibration and contamination
controls. Cosmology examples include observation definitions, full supplied
covariance, shared parameters, baseline recovery and convergence.
Select comparisons appropriate to the actual claim; do not require CPL for an
unrelated signal-analysis problem or multi-seed sweeps for every physics result.
Keep a failed real-data task blocked. A separately authorized synthetic
diagnostic remains separate and cannot supply missing real-data conclusions.

## 5. Human corrections and shared rules
First check whether a reported problem is an execution error, a changed scientific
premise or a missing/contradictory shared instruction. Repair execution errors
within the existing rule. Amend a shared protocol only for a demonstrated gap.
For protocol amendments, preserve the previous text, record the reason and
affected projects, check the revised instruction, and communicate it with
project-specific acceptance criteria. Do not transfer data or conclusions
between independent projects merely because a rule is shared.
In the project records, reopen the earliest affected stage. Preserve earlier
results and mark dependent calculations and claims for revalidation. Check
current data, settings, code and results before accepting a claim again.
Do not imply that prompt updates enforce a scientific test in code. Record
whether adoption was observed, merely requested, or not verified.

## 6. Reporting and delivery
Use complete sentences and distinguish evidence, diagnosis, hypothesis and
expectation. Report actual job IDs, status, measured progress and an appropriately
qualified ETA; do not say unsubmitted work is running. A submitted job can
continue independently. Check its status again when resuming the study.
Build manuscripts from a claim–evidence map, preserve canonical terminology,
verify citation support and compile the active source. Do not introduce
unmeasured novelty, speed, reliability or model-preference improvements.
Use the writing gates and author-approved declarations before submission.
Historical case files are applicable only when that exact project is explicitly
selected. Never treat a past dataset, prior, solver or parameter range as a
default for a new study.
