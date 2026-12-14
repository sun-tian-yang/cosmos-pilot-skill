# Workflow case studies

These profiles describe the three research applications motivating Cosmos Pilot.
They are instructions for source and validation choices, not current progress
reports. Actual measurements, accepted criteria, configurations and completion
states belong to each project's records.

For the Cosmos Pilot manuscript, the cases have complementary roles: extension
of an existing GW analysis, application to a candidate cosmological source, and
joint inference from cosmological observations. This is an argument order, not
a dependency between their data or results. Do not turn this particular case
selection into a compulsory template for unrelated projects.

## GW lensing with blips

Start from the registered lensing paper and its code. Preserve the waveform,
noise, detector conventions and relevant learned components during reproduction.
For transfer to a GW signal with one blip, verify the selected Gengli version,
morphology, time placement, SNR definition and overlap controls. Source-aligned
production counts and file-independent evaluation must come from the project
manifest. Ranking and score calibration do not by themselves validate physical
mechanisms or posterior coverage.

## Cosmic-string burst inference

Ground the cusp formula and detector response in the cited implementation.
Verify amplitude scaling, three-channel projection, whitening and SNR before
using a generated population. Preserve split provenance and a production storage
plan. Evaluate inference with held-out population calibration and suitable
likelihood-based event comparisons. Population coverage alone does not establish
event-level agreement of joint posterior geometry. Cosmic strings are candidate
physical sources; simulated cusp bursts do not establish their detection.

## Bayesian symbolic cosmology

Start from the selected symbolic-regression implementation, including its learned
policy and objective when present. Check the original example and the required
covariance limits, then test the complete target. If it fails, isolate changes
to observables, data, covariance and nuisance treatment under section 3 of
`detailed-research-protocol.md`. CC, BAO and supernova likelihoods need
consistent units and covariance ordering. Use the
project's exact registered releases; never silently substitute an older release.
Derive the study's chosen diagnostic from the fitted expansion history.
For the current model-averaging study, derive w(z) for each retained function
under the stated conservation assumptions. Treat Om(z) as a separate diagnostic
only when requested. Neither derived curve is independent observational data.
Expression validity, likelihood agreement and posterior sampling are distinct
checks. Do not diagnose source-policy failure from a substitute random sampler.

## How these cases inform the workflow

A recorded source comparison can identify an execution mismatch, a scientific
assumption change or an insufficient validation object. Keep those outcomes
distinct and preserve both the accepted checks and the remaining limitations.
The case profiles do not require a specific compute host, model provider, journal
or unpublished numerical result.
