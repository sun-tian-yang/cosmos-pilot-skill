# Cosmological analysis and changes in data releases

Use these checks to connect an observation to a model prediction and decide
which conclusions to revisit when data, calibration or assumptions change.

## Six scientific stages
| Stage | Required scientific object | Check before interpreting |
|---|---|---|
| 1. Acquire data and sources | Papers, code, exact data release and access receipt | Availability, version, licence/access, hashes, selections; stop on missing input |
| 2. Specify the probe observation model | Astrophysical processes, measurement response, selection and systematic errors | Map physical variables to the actual measured quantity; identify nuisance parameters |
| 3. Specify the cosmological model | Theory/equations, parameterization, priors and applicable limits | Units, physical domain, baseline limit and parameter meanings |
| 4. Combine probes and compute | Likelihood blocks, covariance/cross-covariance, shared parameters and computation | Do not assume independence without justification; use CLASS/CAMB/Cobaya only where appropriate |
| 5. Evaluate inference | Posterior summaries, convergence, model comparison or posterior-predictive checks as justified | Match each diagnostic to its question; a smaller minimum chi-square is not model evidence |
| 6. Check the science | Physical consistency, systematic/prior sensitivity, controls and researcher interpretation | Determine which conclusions survive, and which new calculation or revised question follows |

These stages are scientific dependencies, not a mandatory rigid execution order.
Probe and cosmological modelling may be developed together. A GW method case
can use a signal/detector model without running a cosmological Boltzmann code.
Do not force every named software package or diagnostic into every project.
Researchers can revise the question or request checks throughout the analysis.
These six stages describe the scientific calculation. For project planning,
review and delivery, see “Project stages and records” in `../SKILL.md`.

## Data-release revision
1. Preserve the accepted old configuration and results. Record the new release,
   observable definitions, selection, calibration and covariance changes.
2. Determine whether the new release replaces, extends or overlaps the old one.
   Never multiply old and new likelihoods as independent merely because their
   filenames differ. Resolve shared objects and cross-correlations.
3. Identify affected probe models, nuisance parameters, likelihoods, simulators,
   training distributions, derived quantities and manuscript claims.
4. Reproduce a reference-model result for the new likelihood. Compare old/new
   data under matched models, priors and numerical settings where feasible.
   If theory, priors or analysis choices also change, separate those effects
   with explicit comparisons; do not attribute every shift to the dataset.
5. Recompute affected inference and diagnostics. For Bayesian model odds,
   preserve comparable proper priors, model definitions and evidence normalization.
   Report evidence uncertainty. Distinguish posterior shifts, fit changes,
   posterior-predictive discrepancies and actual model preference.
6. Record whether the evidence supports a changed preference, the same preference,
   or no resolved difference. New data may strengthen, weaken or leave a conclusion
   unchanged. Do not infer a mandatory shift from the existence of a new release.
7. Update only supported claims after researcher review. Retain old results as
   version-specific evidence, not as validation of the new dataset.

## Minimal release-comparison record
Record project ID; old/new release locators and hashes; overlap/replacement
status; changed observable and covariance definitions; shared parameters and
priors; unchanged control settings; affected artifact/claim IDs; exact commands;
comparison outputs with uncertainty; human decisions; and revalidation status.
Missing fields remain explicit unknowns rather than inferred successes.

## Failure handling and capabilities
A load failure stops dependent work. A separate synthetic diagnostic requires
an explicit simulation purpose and must remain separate from real-data outputs.
Confirm which files the calculation actually read and how the likelihood or
simulator used them. Retain the source identifiers, load logs and executed
configuration. Rely on an automated check only for the conditions it tests.

## Worked example: two correlated measurements

This is a constructed arithmetic example for testing an implementation. It
uses no survey data and supports no inference about the Universe.

**Request.** “Check the updated likelihood before fitting the model. The
release changes units, reverses the row order and adds a correlation.”

**Reference and criterion.** Hold the prediction fixed. In order A, B, let
the residuals (data minus prediction) be (1, 2) and the independent standard
deviations be (1, 2). The reference chi-squared is 2. Both standardized
residuals equal one. Changing units or consistently reordering rows must
preserve that value. With correlation 1/2, the independent analytic check
is 2/(1 + 1/2) = 4/3. This follows from (u² − 2ρuv + v²)/(1 − ρ²)
with standardized residuals u = v = 1 and correlation ρ = 1/2.
For this example compare absolute differences to 1e-10.

**Full test.** Multiply both measurements and predictions by 10 and the
covariance by 100. Reverse the residuals to (20, 10). Suppose the loader
keeps the covariance in order A, B, giving [[100, 100], [100, 400]].
Solving C x = r and evaluating rᵀx gives 13/3. Save the failed inputs and
stop the fit.

**Diagnosis and retest.** Return to the reference. Changing units alone
gives 2. Reversing only the residuals now gives 4.25 with the independent
covariance. The mismatch first appears when reordering. Check the labels
and apply the same permutation to both covariance axes. With the new units
and order B, A, the independent covariance is diag(400, 100). Retesting
now gives 2. Restore the correlation and repeat the entire test with
[[400, 100], [100, 100]]. The result is 4/3 as expected.

**Project record.** Link the two row orders and matrices in the artifact
index. In the evidence ledger mark the arithmetic as a diagnostic. Record
the decision to match covariance labels to the data, and flag any outputs
using mismatched labels for revalidation. In the workflow record, mark the example
as checked and the fit as pending verification of the actual release and its
reference result.
