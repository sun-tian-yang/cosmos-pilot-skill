# Validation Gates

Validation is the boundary between exploration and a paper-grade research path.

## Minimum Gate

A project passes the preliminary validation gate only when:

1. The core pipeline runs and produces inspectable outputs.
2. At least part of the result matches one of:
   - published paper result
   - public benchmark
   - theoretical expectation
   - trusted third-party result
3. The new result is plausible in:
   - order of magnitude
   - trend
   - physical/statistical meaning
4. The data source, units, parameters, random seed, environment, and code version are clear enough to reproduce.

## If Validation Fails

For a failed transfer, follow section 3 of `detailed-research-protocol.md`.
Keep production and dependent claims on hold during diagnosis. Use the
following checks to investigate the affected comparison:

1. data source and preprocessing
2. units and conventions
3. parameter ranges and priors
4. code logic and boundary conditions
5. statistical estimator or loss function
6. plotting/aggregation artifacts
7. mismatch between the research question and the implemented test

## Expansion Gate

Before expanding to larger runs, require:

- for transfers, the complete target test has passed with all changes present,
  including a full retest after any repair
- baseline result reproduced or explained
- output files stable and named clearly
- logs or run metadata saved
- figure/table generation reproducible
- failure modes identified

## Writing Gate

Before paper-writing mode, require:

- central claim supported by validated results
- at least one clear comparison to literature or benchmark
- uncertainty, robustness, or limitation stated
- target journal gradient updated from actual results
- figures planned around evidence, not decoration
