# Choosing checks for a new study

These examples show how to choose a physical test. Use the sources and
conditions of the study at hand. Each example stands alone and requires
no access to any other project.

## GW lensing with blips

Identify the reference lensing paper and its code. Preserve the waveform,
noise, detector conventions and relevant learned components during reproduction.
For transfer to a GW signal with one blip, verify the selected Gengli version,
morphology, time placement, signal-to-noise ratio (SNR) and overlap controls.
Check the sample counts and independent evaluation split against the study
design and source files. Test the physical mechanism and posterior coverage
separately from classification performance.

## Cosmic-string burst inference

Ground the cusp formula and detector response in the cited implementation.
Verify amplitude scaling, three-channel projection, whitening and SNR before
using a generated population. Preserve split provenance and a production storage
plan. Evaluate inference with held-out population calibration and suitable
likelihood-based event comparisons. Population coverage alone does not establish
event-level agreement of joint posterior geometry. Cosmic strings are candidate
physical sources; simulated cusp bursts do not establish their detection.

## Bayesian symbolic cosmology

Start from the selected symbolic-regression implementation. If a trained model
chooses how to extend an expression, use its actual selection rule and
objective. Check the original example and covariance limits, then test the
complete target. If it fails, isolate changes to observables, data, covariance
and nuisance parameters under section 3 of `detailed-research-protocol.md`.

For cosmic chronometers, baryon acoustic oscillations and supernovae, check
units and covariance ordering against the specified data releases.
Never silently substitute an older release.
Derive the study's chosen diagnostic from the fitted expansion history.
For example, when averaging over expansion histories, derive the dark-energy
equation of state w(z) for each function under the stated conservation
assumptions. Do not count a derived diagnostic as independent data.
Expression validity, likelihood agreement and posterior sampling are distinct
checks. Results from random expressions cannot establish how a trained sampler behaves.

## How these cases inform the workflow

A recorded source comparison can identify an execution mismatch, a scientific
assumption change or an insufficient validation object. Keep those outcomes
distinct and preserve both the accepted checks and the remaining limitations.
