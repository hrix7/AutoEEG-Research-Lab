# Development backlog

## Completed

- 2026-11-12: Correct artifact accounting for arbitrary epoch counts and report null spectral means when all epochs are rejected.

## Completed — 2026-11-13

Hann spectral estimates and off-bin leakage tests.

## Completed — 2026-11-14

Noiseless off-bin recovery/leakage probe on the fixed evaluation grid.

## Completed — 2026-11-15

Validate configuration before generating signal epochs.

## Completed — 2026-11-17

Preset rejection-threshold tradeoffs.

## Completed — 2026-11-18

Reject invalid threshold-study inputs.

## Completed — 2026-11-19

Known-support artifact-family probes.

## Completed — 2026-11-20

Spectral effects of injected artifacts.

## Next priorities

1. Add independently seeded artifact-family sensitivity without threshold tuning.
2. Compare spectral distortions across richer predeclared injection shapes.
3. Review public-data provenance and subject splits.

## Completed — 2026-11-21

Reject unrepresentable spectral power.

## Completed — 2026-11-24

Paired artifact-family noise sensitivity.

## Current ordered next steps

1. Compare spectral distortion over the same predeclared noise cases without selecting thresholds on displayed results.
2. Review public-data terms, exact release/checksums and subject mappings before ingestion; keep synthetic and public-data evaluation distinct.

## Completed — 2026-11-25

Paired noisy-artifact spectra.

## Current next steps

1. Summarize paired spectral changes over the finite scenario grid without population confidence claims.
2. Review real-data license/version/checksums and subject mappings before ingestion.

## Completed — 2026-11-26

Reject overflowing spectral totals.

## Current ordered next steps

1. Summarize paired spectral changes over finite scenarios without population intervals.
2. Review official data terms/version/checksums and subject mapping before any real-data ingestion.


## Completed — 2026-11-28

Paired spectral summary. Summarizes injected-minus-clean alpha-fraction changes separately for artifact family/window across the existing fixed amplitude/noise/seed grid; explicit defined-pair counts and nulls, no threshold selection or population interval.

## Next ordered work

1. Review these conditional diagnostics before expanding experiments; keep descriptive scenarios separate from statistical uncertainty.
2. Review exact public release/terms/checksums and participant mapping before real-data integration.


## Completed — 2026-11-29

Stratified paired spectra. Separate amplitude/noise strata within each family/window instead of interpreting only pooled finite-grid averages. Reuses matched seed pairs, retains defined counts/nulls; no threshold or scenario selection.

## Next ordered work

1. Review conditional strata and failure patterns before changing methods; avoid selecting favorable scenarios.
2. Review exact public-data release/terms/checksums/participant mapping before integration.


## Completed — 2026-11-30

Avoid intermediate spectral overflow. Normalize DFT magnitude before squaring, divide square-root sampling/window factors separately, and compute phase from frequency/fs first. Large representable periodograms no longer fail or become zero solely from intermediate products; genuinely nonfinite output still fails.

## Current ordered next work

1. Review numerical-domain and residual/model-mismatch limits before expanding scenarios.
2. Review exact public release/terms/checksums and participant mapping before real-data ingestion.


## Completed — 2026-12-01

Overlapping Hann/Welch comparison. Accepted epochs now also use averaged one-second Hann periodograms with floor(fs/2) overlap on fixed 1–40 Hz evaluation grid. Demean each segment; explicit helper segment/tail accounting, null zero-power summaries; no window selection or primary rejection changes.

## Next ordered work

1. Review these fixed comparisons and model assumptions before expanding methods.
2. Review exact public release/terms/checksums and participant mapping before real-data integration.

## 2026-12-02

Spectral inputs reject boolean and nonnumeric values explicitly instead of coercion or incidental TypeError.

Next: retain predeclared comparisons; verify public release provenance before data integration.

## 2026-12-03

Expose dependent overlapping segment peak frequencies and start samples; original fixed 10-to-20 Hz noiseless transition probe shows temporal structure hidden by an averaged spectrum. Not uncertainty or change-point inference. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.

## 2026-12-04

Added an independent Parseval energy-conservation oracle across rectangular/Hann windows, including separately computed DC/Nyquist edge contributions. Production method unchanged.

Next: continue meaningful numerical/model checks and reviewed public-data prerequisites; no parameter/seed churn.
