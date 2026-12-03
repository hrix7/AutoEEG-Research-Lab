# Synthetic data provenance

The generator creates 2-second, 128 Hz epochs with a 15 uV 10 Hz sinusoid, a 4 uV 20 Hz sinusoid and Gaussian noise (SD 2, 8 or 16 uV). Every fourth epoch receives an eight-sample 250 uV pulse. A fixed 150 uV peak-to-peak rule excludes contaminated epochs before analysis. The one-sided rectangular-window periodogram covers integer frequencies 1–40 Hz. Outputs include peak frequency, 8–12 Hz power fraction and artifact counts by noise level. Epoch length aligns both sinusoids to DFT bins; this makes recovery easier than real EEG. No filtering, source localization or seizure detection is claimed.

All input data are generated locally by the committed `pipeline.py` from `config.json`. No public dataset is downloaded, no patient records are used, and no data license or access credential is required. The included CSV is a reproducible generated artifact, not collected biomedical measurements. `results/manifest.json` records SHA-256 checksums; `results/results.json` records configuration and generator source hashes. Python random.Random uses explicitly listed seeds. Exact bytes are verified within the same environment; floating-point last bits can vary across platforms. Reproduce on Python 3.11, ubuntu-24.04 for CI parity.

Code and generated synthetic artifacts are released under the repository MIT license. Do not add identifiable health data to this repository. A future public-data extension must document dataset version, source URL, terms, checksum, access constraints, subject-level splits and exclusions before running.


November 28 diagnostic extension: Summarizes injected-minus-clean alpha-fraction changes separately for artifact family/window across the existing fixed amplitude/noise/seed grid; explicit defined-pair counts and nulls, no threshold selection or population interval. Existing primary generator, seeds and detector/model settings are unchanged.


November 29 extension: Separate amplitude/noise strata within each family/window instead of interpreting only pooled finite-grid averages. Reuses matched seed pairs, retains defined counts/nulls; no threshold or scenario selection. Primary generator, model/detector settings and seeds unchanged.


November 30 numerical correction: Normalize DFT magnitude before squaring, divide square-root sampling/window factors separately, and compute phase from frequency/fs first. Large representable periodograms no longer fail or become zero solely from intermediate products; genuinely nonfinite output still fails. Generator inputs, primary data and predeclared seeds remain unchanged.


December 1 method extension: Accepted epochs now also use averaged one-second Hann periodograms with floor(fs/2) overlap on fixed 1–40 Hz evaluation grid. Demean each segment; explicit helper segment/tail accounting, null zero-power summaries; no window selection or primary rejection changes. Primary generated inputs and source seeds unchanged.

## 2026-12-03

Expose dependent overlapping segment peak frequencies and start samples; original fixed 10-to-20 Hz noiseless transition probe shows temporal structure hidden by an averaged spectrum. Not uncertainty or change-point inference. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.
