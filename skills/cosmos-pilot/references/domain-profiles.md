# Domain Profiles

Use this file when `cosmos-pilot` needs domain-specific judgment. Do not treat all research projects as the same generic workflow.

## GW / Gravitational Waves

Use for:

- compact binary coalescence, burst, ringdown, stochastic background
- cosmic string bursts, CCSN GW, standard sirens
- glitch contamination, detector noise, waveform inference
- LIGO/Virgo/KAGRA, ET, CE
- SBI, NPE, FMPE, normalizing flows, transformer posterior inference for GW

Resource inventory:

- waveform family or phenomenological signal model
- detector network and sensitivity curve / PSD
- noise model: Gaussian, colored, real strain, glitch snippets
- injection parameters and priors
- sampler or SBI model
- training/validation simulation budget
- posterior diagnostics and coverage tools

Minimum validation:

1. Reproduce a known waveform, spectrum, SNR, posterior, or benchmark case.
2. Show injection/recovery on at least one controlled setting.
3. Check posterior calibration or coverage for SBI work.
4. Compare against MCMC or analytic expectation when possible.
5. For glitch projects, scan overlap in time/frequency/SNR and show bias or degeneracy structure.

Typical figures:

- waveform / Q-transform / spectrogram
- detector PSD and signal band
- injection vs recovery plot
- posterior corner plot
- coverage / SBC / calibration plot
- bias vs glitch SNR or mismatch plot
- confusion / misidentification rate

Common risks:

- treating synthetic Gaussian noise as realistic detector behavior
- using a waveform outside its validity regime
- weak or arbitrary priors
- SBI posterior not calibrated
- missing comparison to MCMC or benchmark
- glitch model too simple to support broad claims

Likely journal gradient:

- 冲刺: PRL, Nature Astronomy, ApJL when the result is broadly important and strongly validated
- 稳妥: PRD, CQG, JCAP, MNRAS depending on physics vs astrophysics emphasis
- 保底: EPJC, PDU, specialized data/method venues depending on result strength

## 21cm / Cosmic Dawn / EoR

Use for:

- 21cm forest, global signal, tomography
- cosmic dawn, dark ages, reionization
- IGM temperature, spin temperature, neutral fraction
- dark matter/dark energy effects on 21cm
- SKA, HERA, LOFAR, MWA, EDGES/SARAS-style global signal

Resource inventory:

- redshift and frequency range
- observable: forest, brightness temperature, power spectrum, global signal, tomography
- IGM thermal and ionization model
- source population and radio background assumptions
- cosmology and dark-sector model parameters
- foreground, instrumental noise, beam, resolution assumptions
- simulation or semi-analytic toolchain

Minimum validation:

1. Reproduce a baseline thermal history, brightness temperature, optical depth, power spectrum, or forest signal from literature.
2. Check redshift-frequency conversion and units.
3. Verify limiting cases: no exotic physics, high/low temperature, neutral fraction limits.
4. Show sensitivity to foreground/noise or state that it is an idealized theory-only study.
5. Make assumptions about source population and IGM model explicit.

Typical figures:

- redshift timeline / mechanism diagram
- global signal curve
- 21cm forest spectrum
- optical depth / absorption feature plot
- power spectrum vs k and z
- parameter sensitivity plot
- forecast constraints / posterior contours

Common risks:

- mixing redshift and observed frequency inconsistently
- hiding foreground or instrumental assumptions
- overclaiming detectability
- source population assumptions dominating the result
- AI-generated or schematic figures with inaccurate physical axes
- not separating thermal history from structure-formation effects

Likely journal gradient:

- 冲刺: PRL, Nature Astronomy, ApJL when there is a sharp, broadly significant prediction
- 稳妥: PRD, JCAP, MNRAS, ApJ depending on theory/observation balance
- 保底: PDU, EPJC, specialized instrumentation/forecast venues when scope is narrower

## Traditional Cosmology / Parameter Inference

Use for:

- CMB, BAO, SN, DESI, weak lensing, clusters, LSS
- H0 tension, S8 tension, dark energy, modified gravity
- MCMC, nested sampling, likelihoods, Boltzmann solvers
- CAMB, CLASS, Cobaya, MontePython, CosmoMC
- parameter constraints and model comparison

Resource inventory:

- datasets and exact releases
- likelihoods and covariance matrices
- model parameters and priors
- baseline ΛCDM or reference model
- Boltzmann solver and version
- sampler settings and convergence diagnostics
- chains, derived parameters, plotting scripts

Minimum validation:

1. Reproduce a baseline ΛCDM or published constraint before claiming new physics.
2. Check likelihood, covariance, units, and parameter conventions.
3. Confirm MCMC convergence using R-hat, ESS, trace plots, or equivalent diagnostics.
4. Inspect prior sensitivity and degeneracies.
5. Compare Δχ², evidence, AIC/BIC, or posterior shifts with a justified metric.
6. Verify dataset consistency and avoid mixing incompatible releases silently.

Typical figures:

- corner plot / triangle plot
- 1D posterior comparisons
- residuals against data
- H(z), D_M/r_d, fσ8, distance modulus curves
- parameter tension plot
- χ² contribution table
- model comparison table

Common risks:

- non-converged chains
- inconsistent datasets or covariances
- hidden prior-driven conclusions
- outdated likelihoods or release names
- claiming tension relief without model comparison
- overinterpreting small Δχ² improvements

Likely journal gradient:

- 冲刺: PRL, Nature Astronomy when tension/new-physics claim is robust and broadly important
- 稳妥: PRD, JCAP, MNRAS, PDU
- 保底: EPJC or methodology-focused venues depending on novelty and dataset strength

## Hybrid / Cross-domain

Use when more than one domain is essential.

Examples:

- GW standard sirens for cosmology
- 21cm constraints on dark matter or dark energy
- SBI methods for cosmological or GW inference
- joint CMB/BAO/GW constraints

Rules:

1. Pick one main domain and one or more auxiliary domains.
2. Apply the main domain's validation gate first.
3. Apply auxiliary checks only to the part of the project they govern.
4. Do not blur assumptions across domains.
5. For journal routing, decide whether the novelty is physics, astrophysics, data analysis, or method.

Output requirement:

Always state:

- Main domain:
- Auxiliary domain:
- Which validation gate controls the project:
- Which assumptions come from each domain:
