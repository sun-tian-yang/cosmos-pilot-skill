# Cosmology analysis cycle and changing data releases

## Scope and source
This protocol codifies the researcher's six-stage cosmology diagram and the
project's existing likelihood, covariance and evidence requirements. It is an
instructional protocol, not a new numerical method or evidence that automatic
data-release reanalysis has been implemented. Introduced on 5 November 2026;
do not retroactively attribute it to earlier case runs.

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
Human–AI discussion surrounds all six stages; it is not an additional seventh
solver step. The existing S0–S10 project lifecycle remains separate.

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
The skill cannot prove data use by saying it used the data: require actual file
identity, loader logs and the executed likelihood or simulator configuration.
Do not claim the current platform automatically detects scientific misuse
unless a corresponding executable validator has been registered and tested.
