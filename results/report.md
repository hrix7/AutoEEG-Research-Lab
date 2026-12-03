# Verified synthetic experiment

Educational engineering benchmark. No clinical validity is claimed.

Generated from `config.json` by `pipeline.py`. Metrics are computed, never hand-entered.

```json
{
  "artifact_family_probe": {
    "cases": [
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.7228816040868177,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.6059316119806524,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "pulse",
        "injected_amplitude_uV": 30,
        "peak_to_peak_uV": 63.37324022483098,
        "rejected": false,
        "signal_sha256": "146efbc091cd71bbaf1fa56acd76a89f8f9e4926f641e7cccc136d554adeee2e",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.2686834878791994,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.18192095097852998,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "pulse",
        "injected_amplitude_uV": 100,
        "peak_to_peak_uV": 133.37324022483097,
        "rejected": false,
        "signal_sha256": "cf343c424949a8920619db2e3de4eedbf55a8d65541c55738926154b1e8b0907",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.09392531074906697,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.0684468531479579,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "pulse",
        "injected_amplitude_uV": 250,
        "peak_to_peak_uV": 283.37324022483097,
        "rejected": true,
        "signal_sha256": "f89ec2200d2494d2fcdd63ec7f871998d8bb7af01901a52abca3ceaeed02c562",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.8129775085855773,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7232189817190062,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "blink",
        "injected_amplitude_uV": 30,
        "peak_to_peak_uV": 62.95309673289945,
        "rejected": false,
        "signal_sha256": "e4fcfd0dde9a5596af689f323b9eca8d888b7c06ae5a2772f248cf5ef4f96efc",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.3471598081074349,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.21471317461374628,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "blink",
        "injected_amplitude_uV": 100,
        "peak_to_peak_uV": 132.2805815470125,
        "rejected": false,
        "signal_sha256": "32bb90d134dafb0716e04e15d2bc297616112de40f4322e7175c7a38f1bf3a43",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07654554769487525,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.03949936880181495,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "blink",
        "injected_amplitude_uV": 250,
        "peak_to_peak_uV": 281.6866201124155,
        "rejected": true,
        "signal_sha256": "a11b519b0a58df317b32d737bc9ec88fa2fca310b515d8cb525ee43516e2edfc",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.8584758200772707,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7973260313595156,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "muscle",
        "injected_amplitude_uV": 30,
        "peak_to_peak_uV": 72.55885636114562,
        "rejected": false,
        "signal_sha256": "add873c6742ed89f9f83064f4220e1e4bd20e237cec15a8e9d675f65fb911b0d",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.47332642066253433,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3222269561751266,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "muscle",
        "injected_amplitude_uV": 100,
        "peak_to_peak_uV": 193.8014373208415,
        "rejected": true,
        "signal_sha256": "583fe36f3f8fb83aa07b7394953285952b70383ca3af80e5fedbc8e57ef06d8d",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.1319103099666308,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07262780293677662,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "muscle",
        "injected_amplitude_uV": 250,
        "peak_to_peak_uV": 482.893162469854,
        "rejected": true,
        "signal_sha256": "b5b200d9053e401a4287e1118b59593544c97d391ae19a4b627136aec9d87a18",
        "start_sample": 64
      }
    ],
    "clean_diagnostic_spectra": [
      {
        "alpha_fraction": 0.9336099585062241,
        "peak_hz": 10,
        "window": "rectangular"
      },
      {
        "alpha_fraction": 0.9336058859664749,
        "peak_hz": 10,
        "window": "hann"
      }
    ],
    "interpretation": "Separate noiseless nine-case probe: fixed floor(fs/4)-sample rectangular pulse, sin-squared blink-like deflection, or 30 Hz sinusoid under the same envelope. Names describe teaching shapes, not validated physiological artifacts. Known injection window; primary epoch generator/noise stream/threshold unchanged. No tuning or clinical inference.",
    "spectral_scope": "Spectra are diagnostic on every probe signal, including rejected cases; they do not bypass primary rejection. Compare fixed-grid peaks/alpha fractions with the clean two-sinusoid reference. No fitted threshold or clinical interpretation."
  },
  "artifact_noise_probe": {
    "cases": [
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.709736728924711,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5865311242471726,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "382a8d886d513e55f0cd509f63a32717f4b2316f8af15ce8a84b56a04a6c4a8e"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.2661282447265434,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.17845395580545947,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "f14cc6f218a446d25b21bedb670259e142db9b40fa552c987c81fe677a9ff8ca"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.09383582634185213,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06791351845494731,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "f196f68480683ba44337e0daa10ff42bd08bf70093e75ea47e258094bd7f113b"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.7967365676071393,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.6965206486387833,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "0d0d58195fcf037c493b0e1ad2de1712dfbe57b6bcb9256cc5eac347b879ed77"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.34065651818765685,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.2073449065316896,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "d2523809fbc916407677c35003f60bfa921aab6d7ac585b6a87d13f711ad67d7"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07575107049446285,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.03849069412840761,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "01ca870b3b0203e39addebedf6ca69fb6fb4df4e0137c5a17951d3ce6e9cfea5"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.8523061798259152,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7902553052017793,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "2f68580f21844e5fc0d202e164856017f4c9826ef20f7910fa58be076ecfe55a"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.473848950859913,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3218208744074873,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "c761988bb2e6e40b7ab379037488aac9faa9bdd3a179e130e2838fd358f1f4a3"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9225367079360822,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9140717322970915,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.13238785284744164,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07219921596653565,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "bf0d5c763762810adaa7fea3c78f93324d1073f92c4bd7322b6bdc332088c69b"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.6350980157268191,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4990988163643567,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "cc39e448fce912ae4c78b6f0bf6e9f6f77233a75169518be16475686e98ff159"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.2551371818690146,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.16709151589179386,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "d67a58ac03be939891bb5fbf86d0d8f079d282305c8a2f50a638a4525e73b974"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.09344125193882244,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06639440374596481,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "964a880001740eded6a9ef91aadbdf626f250187b6dc37e00fdc568b64012098"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.6972637944119519,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.567048480274811,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "a69a0f98e1999db75bbdc49e645f1bb9cbbe6e95aa930681d32a56b8062df1c1"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.31296320040808817,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.1831885455959491,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "6d1f801ac19d235d3338fa0bbd3c30a479e87c538f0e296a16e2dc41d51bd577"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07333035681830519,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.035911644694795734,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "15ff238c13c8c9d59c87b55386c6eb200ca7cd11893eb9a7753b129d145e74ac"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.7680180420447423,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.6840056645646126,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "89345bb6de5a5ffc2fbf81c27df1bc846e957ced844d41fee6ad874dbceb8e6f"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.45435872805512567,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3072870344855936,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "a0149a1189f39ec82e25525ed2e96526999e892ef727668ecbb1ba2afbf05b83"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8153418760001054,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7521159291796212,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.1327418697397549,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07099638950243731,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "0cb0c71d15db6d6b680e01a4f2a9f6754b0bdd010e2812a278132c47d38ec166"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.5030166262048561,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3696664027637029,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "1819f54cb4e50f9bd9e04ab9317adb3f694d1c78bb147b4c2ee982eefbb15b04"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.23516143253957425,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.15111290412918196,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "eef07b9a921e41ec24cdf2bdd81db4788e8adb479d5983d070c238285d858f39"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.09264859482290465,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06457607830694677,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "d2a60777e772daf1125728af9ef10684bcbf87cf21991a78d1d5990e41e34b6d"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.5264224534494013,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3870492887990504,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "272a25dfb64e734b1f2e2ee9d554bf56bdbccc4855d0c6ae7248760774fef40a"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.26703708529395853,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.15178959971398154,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "d87272502986ce3b2e98e52cd19f88cfcd81d3609c3f54f64239cf6314ebd46d"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07015311007702374,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.033522442956653235,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "81b00228c443a599d18986a1ec4c9d87d686f219a9347f98ab3d0aba51186a57"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.5877154863656189,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4751528171740194,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "b02643209a60e302f919eacbb95b46fa3285e9efa32ded1c9ba59874fa2e6379"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.39408444728523706,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.2654251915778248,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "9bf0be1c2629baa718af963657edebc5ce6713b2775aee23b16844bd2df4d6d1"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6079911977386002,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4924898279295361,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.13077442927070126,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06968125572588475,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "ff1dba1f516d714ec3c88fa22197a90fcad0f9519eefdafc2d7541c691d904a5"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.7103597473347437,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5962647417320203,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "0feee8be287c9997f57da42f87a39484a610f83e04455a62428e7ee941c44f71"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.26422804408901185,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.18093339426066052,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "9e5d15b0007b18128fa09f58f6d034f37521562d09ed485301572c71df5ab9ac"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.0928450292236382,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06834175660209546,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "ead006605add229e62ca3050ea60e5fdc642b56b7c8d7f34a9202e9133a5e530"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.794760626645487,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7031468102067536,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "599ab78702f80416d0f2811e4c2a932f531fd5ffc2b1d9e72042a50bdebf70d2"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.337261552689695,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.2109579581235491,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "d9ec89875833f62f27f18d56c89b06372beec12f0b0072c382d7be168618022b"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07500729900379988,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.0392956214597889,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "652cbb6ac369b05480067d1c415deb1fb8e453fbde57765d874444f8d612e969"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.8490145205502382,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7861614017445965,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "ace87b549f93bdcdb4d2b1301e75bbd23ddd6f76bd190ae965b234ba8c0a6429"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.4672505286001234,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3209527248199893,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "12613df8d0827c2573837f410f5bc0e3c98830281c1cf5a2d28fb0af4ed62b5f"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9252840990861404,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9181472757458512,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.13036938246363886,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07275424485365435,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "1c503ef6dba81cfe267f5cc549589e16781b965ef5369c371e43c8e3c38f43be"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.6331474604789992,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5368277774815516,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "5f2041b737c65610d53a7d16ab0b6ce798185988124e2050ff6aab81672f3654"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.24751801858441716,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.1764111342056934,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "9e329eb89bcf6a4dd70ac9f8d45000f44539aab8b78b5755423d603a1e5d548e"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.08953110044382395,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06801645501126884,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "af40fcf7cbb94f5dae1664323553068792253f349edce770326d03ae6932877c"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.6865241561718534,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5991824668640967,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "57c44ea55f7b03c76dda338663eb2dfee05969bf7052d4cd98f99b7de4f55e7c"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.30048464075108283,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.19654504478459792,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "8079623083991e5da646166f13dfab669491790882b9f43c0a26bc43461b679b"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07049618867014189,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.03885833697852588,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "47292ee4b0e04c7273ff414fd368d749eb2b369f1dc7a4c36a0210b3e040cd3f"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.7527548669402861,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.6875157576373628,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "f277340f10c4ff40435c04a247892efc2741a378a9ac14ea726dfaca15fc01a0"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.4294044813542155,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3062169377718486,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "0b05e0894c306ff5cffb98ca160248c838ef980ea5e91f1aab0b497de4ee3a66"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8185165186758688,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.784955604533025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.12480947467786416,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07302583199539478,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "b778866fbf3e353adc67a7ee258522d93bb79b35f64e91320dc26eec8b8a4c97"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.4896037661635235,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.42844957076798174,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "23c231031e0d6af55f0d4db8deb6fe0fea041194910e26b577f3f87d295d4336"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.22034204469539342,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.16754041261804722,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "58d65ea276c8091b6e804be3769401c71985335277c6eaec4ae2a6ac277d6013"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.08503121182911706,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.0675655479854968,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "20cf6d008b8c4415934a60a2c77074d4d5608d2b3e096a2bef91d5b418864071"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.5027779905762105,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4416513856197141,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "32f2e65d93a25812f563a88c3abf1c9069c7cf21862f0820af3bbcd2390e9369"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.2462890160339818,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.17401056417740635,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "7006abe9e0d0bb741a7cdce4ae8b76b3e7b2a7be5f130e9223b42cdbd4658864"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.06493346288153491,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.03865891165177687,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "449d3191e79da5219891335811aa064467d124605f82c73f9b4de309ba53e8e8"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.5572853731592325,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5077132568062258,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "b1c88fa7858a7853519c4c695b8d7e36a632c6aa537c87c90ea2b24631289d70"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.35330919934447336,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.2699879546747639,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "b1fade6b469632d24a9b1ccf1da3a8679d7433af294e170d98299cf4c7437e10"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.5965800032731549,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5569173582933972,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.11587593146215422,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07313492598425167,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "57d92f5cc1b4271de6f256f56498b06e3dd8c41212e7400a98e516dee5f92674"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.7163982620457389,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5908753528773696,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "02ac88cf7498ea095260d0b69e3213ea63ca0629c1906864a5df3ea3afaf73f2"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.2648256788317553,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.17631490367041622,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "ce768326a095ab4fbb4188c9386ff77d4f8626cd9fee622b4bbe841769b883a6"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.0921715458703387,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06651020342680532,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "6368045dbb3de646b5d0789434fc61a9241e20f88b3e0512e4e6d979c346b165"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.8081287023165785,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7146475306083895,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "b038a0bcf0eba7c4622d0607ec885c49db948bb7131ea4f2ad6c5e18213de300"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.34582904976482465,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.2118404826398571,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "b832696413ef2dd57b507cec96d846bf2240a2a619e4fa5fa102eac536399552"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07644778167559778,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.039114371281201266,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "92da341390fc0186fbd2a3493a2de05eaa773eab592ddfac4013e359042ae39e"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.8463175481268143,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7834903285117849,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "1f8f06f55d6d816a8dd113d74533b9ff424d3fdf6147cf4620143bef9f559a9f"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.4641266814477347,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3149067245952545,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "227c818adf88adcaa22ee98c0416bd437b41f97a7a94fa44b0a45ab93aa04373"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.9267333410560842,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.9249970516378787,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.1298673835871332,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07115370995541274,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "5d1af8d9df7b6bae4729515ac4e056329cd3189d0410d7f1d5ac022d2dc08e2f"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.6531749815407583,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5068015237870475,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "f073dcd20c78ceaece7540cb64c6bc42e6e874eff8a9992f91ee4d645d84d9e9"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.25324054477754354,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.16128309362582716,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "96472a5b7c07108eebbd7774c0675850884a7d06318503ea122f4cdc33caccb2"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.08792227049742037,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06153676863650533,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "1d84edb6a6b872de1c19414e2ce78073fab2b462535c2e131c3bde2410898163"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.7271895793930524,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.609241347269403,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "79cbf85f9835c3556a627cdabf46e6d9aa744ec869baffc9b73503747fbb804a"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.33677608287391536,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.20393754309670986,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "c8ecb71e2ad99421441efc4bca2f3464d91b5f00962b4367967cc113b933a43a"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07872063376060974,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.04010464613446946,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "ee758dc0bd9e2ddbf941c181dfcc40847c3a73c96fbe187edba658bff8d6d251"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.7417288213861664,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.6493421270668984,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "56cb4c03f6e91fdb8b0675bbaf0775be6e3e6a2217e6a6853e17874089fb056e"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.4248938981198586,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.28748950655061795,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "ac0b5d4e051d56727aa3a3f32ec359eb7b80ae4d9ffea8bd007cbb1e8b56cfb1"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.8168739219370345,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.7578251857592025,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.12675923111822504,
            "peak_hz": 29,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06963415366105513,
            "peak_hz": 29,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "d31bb9e3f2e4b54b47b625a896f65b81e3d1318140d7bdc085d942946a09a94b"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.5294589918394196,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.38388117770716595,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "516f35affdce22f45da8486505123d7e5361f28ab090f0db717ad171c35a5b91"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.23971733749660845,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.1470645107836968,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "fc9ea45edb6cfd3e9d92e9ba6fcf58e1696275d257520159cf88bb5122d281a7"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.08472773364952366,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.056931906095841804,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "05f108ac1f0b8d166248ba273e32d10705b87809ec19abf80e4230ed7b366cfe"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.5687383769170936,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4400396514404042,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "01b9b1a1fa139e48ef7f4a79ce3864e3fde3e239f16e996e45caba323d2afeeb"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.31822380193568744,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.1970317132251691,
            "peak_hz": 2,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "4a128cc5d3c998f25b0d132551b33623ccf4cc68026bc8e19db4d353b447bdec"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.08719038696886829,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.04605974767219527,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "5b01409abfde8ea9093acf8239f995da188a64fdb0f1c19a93c0e7adfdaa66a7"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.5661812245554169,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.45311925080648424,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "8f7731e58b842dd872cb49fb8e51b4a1c857ce447ebc947e878022701c5e4b44"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.36763696821699016,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.25243187924922356,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "12eab0b07298ebed98b404df190a9dde1a7db2e6a7797ce02e15f2c9a6bdda7c"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.6141160220732265,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.5041529334506255,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.12896846918317043,
            "peak_hz": 29,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07374859138261487,
            "peak_hz": 29,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "fafd9842062d6718b4ec1d2ff6035cf8f2d954024bc50f4918dc0ca00fdfa56f"
      }
    ],
    "method": "Three predeclared noise seeds seed+5000..5002; paired base noise across nine teaching artifacts and matched clean comparator. Fixed rejection threshold, no tuning. Separate RNG from primary epochs. Descriptive finite scenario grid, not population sensitivity or clinical validation.",
    "paired_alpha_fraction_summary": [
      {
        "defined_pairs": 27,
        "family": "blink",
        "maximum": -0.06411328201022132,
        "mean_injected_minus_clean": -0.4656232708115021,
        "minimum": -0.8858826803566775,
        "window": "hann"
      },
      {
        "defined_pairs": 27,
        "family": "blink",
        "maximum": -0.04537764515613285,
        "mean_injected_minus_clean": -0.42762324361299586,
        "minimum": -0.8502855593804864,
        "window": "rectangular"
      },
      {
        "defined_pairs": 27,
        "family": "muscle",
        "maximum": -0.01733701075551669,
        "mean_injected_minus_clean": -0.3965709496224103,
        "minimum": -0.853843341682466,
        "window": "hann"
      },
      {
        "defined_pairs": 27,
        "family": "muscle",
        "maximum": -0.020275711372981342,
        "mean_injected_minus_clean": -0.35663448491632244,
        "minimum": -0.796865957468951,
        "window": "rectangular"
      },
      {
        "defined_pairs": 27,
        "family": "pulse",
        "maximum": -0.12027175574345955,
        "mean_injected_minus_clean": -0.4898011016849507,
        "minimum": -0.8584868482110734,
        "window": "hann"
      },
      {
        "defined_pairs": 27,
        "family": "pulse",
        "maximum": -0.08465703023380688,
        "mean_injected_minus_clean": -0.46272123669785253,
        "minimum": -0.8345617951857455,
        "window": "rectangular"
      }
    ],
    "stratified_alpha_fraction_summary": [
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.21034952102948923,
        "mean_injected_minus_clean": -0.21430035674229833,
        "minimum": -0.21755108365830822,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.1485838384897995,
        "mean_injected_minus_clean": -0.17314147502117935,
        "minimum": -0.18577313766892833,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.06411328201022132,
        "mean_injected_minus_clean": -0.09493993127146337,
        "minimum": -0.11526597267368305,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.7067268257654019,
        "mean_injected_minus_clean": -0.7090242374619086,
        "minimum": -0.7131565689980216,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.5538876426624927,
        "mean_injected_minus_clean": -0.570408528664864,
        "minimum": -0.5884105597484272,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.3071212202254564,
        "mean_injected_minus_clean": -0.34357608085233393,
        "minimum": -0.3829067941159908,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.8755810381686839,
        "mean_injected_minus_clean": -0.8801051242704746,
        "minimum": -0.8858826803566775,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.7162042844848255,
        "mean_injected_minus_clean": -0.7266740305546859,
        "minimum": -0.7460972675544991,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.4580931857784302,
        "mean_injected_minus_clean": -0.4784396724643111,
        "minimum": -0.5182584466416202,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.11860463873950566,
        "mean_injected_minus_clean": -0.12497608383636734,
        "minimum": -0.13052347244065343,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.08968434254398205,
        "mean_injected_minus_clean": -0.11325159554538371,
        "minimum": -0.13199236250401547,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.04537764515613285,
        "mean_injected_minus_clean": -0.07358280071409203,
        "minimum": -0.09380201269694433,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.5809042912912595,
        "mean_injected_minus_clean": -0.5836023424787101,
        "minimum": -0.5880225463964455,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.4800978390631191,
        "mean_injected_minus_clean": -0.5001694641933074,
        "minimum": -0.518031877924786,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.295892220137539,
        "mean_injected_minus_clean": -0.3290457732737846,
        "minimum": -0.35029098723917307,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.8467856374416194,
        "mean_injected_minus_clean": -0.8491159989681488,
        "minimum": -0.8502855593804864,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.7381532881764247,
        "mean_injected_minus_clean": -0.7427283791213173,
        "minimum": -0.748020330005727,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.5269256351043582,
        "mean_injected_minus_clean": -0.5321367543858515,
        "minimum": -0.5378380876615765,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.12381642709531215,
        "mean_injected_minus_clean": -0.13243634140755356,
        "minimum": -0.1415067231260938,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.06811026461500858,
        "mean_injected_minus_clean": -0.09134439006765831,
        "minimum": -0.10848305869230412,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.01733701075551669,
        "mean_injected_minus_clean": -0.039191598295609774,
        "minimum": -0.051033682644141265,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.5922508578896042,
        "mean_injected_minus_clean": -0.5998452452860301,
        "minimum": -0.6100903270426242,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.44482889469402764,
        "mean_injected_minus_clean": -0.4646344135545962,
        "minimum": -0.47873866676117643,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.2270646363517113,
        "mean_injected_minus_clean": -0.25523836472391553,
        "minimum": -0.2869294036186333,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.8418725163305558,
        "mean_injected_minus_clean": -0.8470362963017396,
        "minimum": -0.853843341682466,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.6811195396771839,
        "mean_injected_minus_clean": -0.6937467814376539,
        "minimum": -0.7119297725376302,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.42280857220365137,
        "mean_injected_minus_clean": -0.44566511552693583,
        "minimum": -0.4837824323091455,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.07023052811016706,
        "mean_injected_minus_clean": -0.07563863319177973,
        "minimum": -0.08041579292926992,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.047323833955363104,
        "mean_injected_minus_clean": -0.0627435287472713,
        "minimum": -0.0751451005508681,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.020275711372981342,
        "mean_injected_minus_clean": -0.03583504633490442,
        "minimum": -0.0479347975178096,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.4486877570761692,
        "mean_injected_minus_clean": -0.45644266239017856,
        "minimum": -0.46260665960834946,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.36098314794497977,
        "mean_injected_minus_clean": -0.38069173636126963,
        "minimum": -0.39198002381717584,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.21390675045336316,
        "mean_injected_minus_clean": -0.23455220274609365,
        "minimum": -0.2464790538562363,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.7901488550886406,
        "mean_injected_minus_clean": -0.7939765097266978,
        "minimum": -0.796865957468951,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.6826000062603506,
        "mean_injected_minus_clean": -0.6888072470257215,
        "minimum": -0.6937070439980046,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.47721676846789896,
        "mean_injected_minus_clean": -0.48102279772298523,
        "minimum": -0.48514755289005607,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.32188253401383093,
        "mean_injected_minus_clean": -0.327848280274753,
        "minimum": -0.3341216987605091,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.2481278270514734,
        "mean_injected_minus_clean": -0.250722867279631,
        "minimum": -0.2530171128152645,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.12027175574345955,
        "mean_injected_minus_clean": -0.1238543228115694,
        "minimum": -0.12846778752541543,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.7356177764916321,
        "mean_injected_minus_clean": -0.7405046019814284,
        "minimum": -0.7486821479674625,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.5850244132878274,
        "mean_injected_minus_clean": -0.5967036585828448,
        "minimum": -0.6085444703273316,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.3413769238003541,
        "mean_injected_minus_clean": -0.3626140973808776,
        "minimum": -0.38937694567535,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.8461582138421442,
        "mean_injected_minus_clean": -0.8514835270656578,
        "minimum": -0.8584868482110734,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.6857215254336564,
        "mean_injected_minus_clean": -0.6996496973593699,
        "minimum": -0.7169391495217562,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.4279137496225893,
        "mean_injected_minus_clean": -0.45482886242842446,
        "minimum": -0.48935181030790037,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.21033507901034532,
        "mean_injected_minus_clean": -0.2126864699243711,
        "minimum": -0.21492435175139668,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.1636989403962762,
        "mean_injected_minus_clean": -0.17643728628881072,
        "minimum": -0.18536905819686966,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.08465703023380688,
        "mean_injected_minus_clean": -0.09886927962572745,
        "minimum": -0.10697623710963133,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.6564084632095388,
        "mean_injected_minus_clean": -0.6597907268103321,
        "minimum": -0.661907662224329,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.5602046941310909,
        "mean_injected_minus_clean": -0.5649455237940112,
        "minimum": -0.5709985000914517,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.372829765199026,
        "mean_injected_minus_clean": -0.3744888027844685,
        "minimum": -0.37623795857776143,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.82870088159423,
        "mean_injected_minus_clean": -0.8319005822141592,
        "minimum": -0.8345617951857455,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.721900624061283,
        "mean_injected_minus_clean": -0.7266125645776473,
        "minimum": -0.7289854182320449,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.5115487914440378,
        "mean_injected_minus_clean": -0.5187598942611453,
        "minimum": -0.5293882884237028,
        "noise_sd_uV": 16,
        "window": "rectangular"
      }
    ]
  },
  "conditions": [
    {
      "accepted": 12,
      "artifact_false_negatives": 0,
      "artifact_false_positives": 0,
      "artifact_injected": 4,
      "artifact_true_negatives": 12,
      "artifact_true_positives": 4,
      "hann_mean_alpha_fraction": 0.9197819990083852,
      "hann_mean_peak_hz": 10,
      "mean_alpha_fraction": 0.9244013070379887,
      "mean_peak_hz": 10,
      "noise_sd_uV": 2,
      "rejected": 4,
      "rejection_tradeoffs": [
        {
          "false_negatives": 0,
          "false_positives": 0,
          "precision": 1.0,
          "recall": 1.0,
          "threshold_uV": 75,
          "true_negatives": 12,
          "true_positives": 4
        },
        {
          "false_negatives": 0,
          "false_positives": 0,
          "precision": 1.0,
          "recall": 1.0,
          "threshold_uV": 150,
          "true_negatives": 12,
          "true_positives": 4
        },
        {
          "false_negatives": 4,
          "false_positives": 0,
          "precision": null,
          "recall": 0.0,
          "threshold_uV": 300,
          "true_negatives": 12,
          "true_positives": 0
        }
      ],
      "spectral_epochs": 12,
      "welch_mean_alpha_fraction": 0.9147196688518504,
      "welch_mean_peak_hz": 10,
      "welch_method": "Accepted epochs only; one-second Hann segments with floor(fs/2) overlap, fixed 1\u201340 Hz grid, no window tuning. Undefined spectral fractions remain null.",
      "welch_spectral_epochs": 12
    },
    {
      "accepted": 12,
      "artifact_false_negatives": 0,
      "artifact_false_positives": 0,
      "artifact_injected": 4,
      "artifact_true_negatives": 12,
      "artifact_true_positives": 4,
      "hann_mean_alpha_fraction": 0.7620219876051486,
      "hann_mean_peak_hz": 10,
      "mean_alpha_fraction": 0.8163211137423881,
      "mean_peak_hz": 10,
      "noise_sd_uV": 8,
      "rejected": 4,
      "rejection_tradeoffs": [
        {
          "false_negatives": 0,
          "false_positives": 0,
          "precision": 1.0,
          "recall": 1.0,
          "threshold_uV": 75,
          "true_negatives": 12,
          "true_positives": 4
        },
        {
          "false_negatives": 0,
          "false_positives": 0,
          "precision": 1.0,
          "recall": 1.0,
          "threshold_uV": 150,
          "true_negatives": 12,
          "true_positives": 4
        },
        {
          "false_negatives": 0,
          "false_positives": 0,
          "precision": 1.0,
          "recall": 1.0,
          "threshold_uV": 300,
          "true_negatives": 12,
          "true_positives": 4
        }
      ],
      "spectral_epochs": 12,
      "welch_mean_alpha_fraction": 0.7216019202468228,
      "welch_mean_peak_hz": 10,
      "welch_method": "Accepted epochs only; one-second Hann segments with floor(fs/2) overlap, fixed 1\u201340 Hz grid, no window tuning. Undefined spectral fractions remain null.",
      "welch_spectral_epochs": 12
    },
    {
      "accepted": 12,
      "artifact_false_negatives": 0,
      "artifact_false_positives": 0,
      "artifact_injected": 4,
      "artifact_true_negatives": 12,
      "artifact_true_positives": 4,
      "hann_mean_alpha_fraction": 0.5445426197932011,
      "hann_mean_peak_hz": 10,
      "mean_alpha_fraction": 0.6285293325330542,
      "mean_peak_hz": 10,
      "noise_sd_uV": 16,
      "rejected": 4,
      "rejection_tradeoffs": [
        {
          "false_negatives": 0,
          "false_positives": 12,
          "precision": 0.25,
          "recall": 1.0,
          "threshold_uV": 75,
          "true_negatives": 0,
          "true_positives": 4
        },
        {
          "false_negatives": 0,
          "false_positives": 0,
          "precision": 1.0,
          "recall": 1.0,
          "threshold_uV": 150,
          "true_negatives": 12,
          "true_positives": 4
        },
        {
          "false_negatives": 0,
          "false_positives": 0,
          "precision": 1.0,
          "recall": 1.0,
          "threshold_uV": 300,
          "true_negatives": 12,
          "true_positives": 4
        }
      ],
      "spectral_epochs": 12,
      "welch_mean_alpha_fraction": 0.49159079301515274,
      "welch_mean_peak_hz": 10,
      "welch_method": "Accepted epochs only; one-second Hann segments with floor(fs/2) overlap, fixed 1\u201340 Hz grid, no window tuning. Undefined spectral fractions remain null.",
      "welch_spectral_epochs": 12
    }
  ],
  "interpretation": "Spectral recovery on generated sinusoids only; no disease labels or patient data.",
  "off_bin_probe": {
    "amplitude": 1,
    "estimates": [
      {
        "absolute_peak_error_hz": 0.3000000000000007,
        "far_grid_fraction": 0.06283966699555595,
        "peak_hz": 10,
        "window": "rectangular"
      },
      {
        "absolute_peak_error_hz": 0.3000000000000007,
        "far_grid_fraction": 2.6016735469837453e-05,
        "peak_hz": 10,
        "window": "hann"
      }
    ],
    "generator_frequency_hz": 10.3,
    "grid_hz": [
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14,
      15,
      16,
      17,
      18,
      19,
      20,
      21,
      22,
      23,
      24,
      25,
      26,
      27,
      28,
      29,
      30,
      31,
      32,
      33,
      34,
      35,
      36,
      37,
      38,
      39,
      40
    ],
    "interpretation": "Noiseless off-bin probe on the fixed integer-Hz evaluation grid; a fractional frequency is not recovered exactly and Hann suppression is not disease classification.",
    "noise_sd": 0
  },
  "welch_transition_probe": {
    "generator": "Original noiseless two-second unit-amplitude signal: 10 Hz in first second, 20 Hz in second. Overlapping segment peaks are dependent diagnostics, not independent replicates or a change-point detector.",
    "summary": {
      "alpha_fraction": 0.48854457509648236,
      "covered_samples": 256,
      "discarded_tail_samples": 0,
      "method": "Average independently demeaned one-second Hann periodograms with floor(fs/2) overlap; evaluate fixed 1\u201340 Hz grid only. Alpha fraction uses this grid, not total Nyquist power. Discarded tail explicit; no fitted window or clinical interpretation.",
      "overlap_samples": 64,
      "peak_hz": 10,
      "segment_peak_hz": [
        10,
        10,
        20
      ],
      "segment_samples": 128,
      "segment_starts_samples": [
        0,
        64,
        128
      ],
      "segments": 3
    }
  }
}
```

Result SHA-256: `0e4d9ddeadcc04e94f6eb7087685702598bff51939b833c57ef0af4aa6dbbbdb`
