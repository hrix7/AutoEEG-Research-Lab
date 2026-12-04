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
        "signal_sha256": "7e8ba6c44f6d4bb14011d1eefadc0f7b7cd47db00f74b9a5439395be745cb95f",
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
        "signal_sha256": "0cfee9827c01cfbadaacebe144dc05e005f4abfaab83691631dda2f6b45bb5cd",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.09392531074906696,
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
        "signal_sha256": "7ca540fdfaf943e2b97489c4a335caee02dcdf20320b1500d6472767e863f8f9",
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
            "alpha_fraction": 0.7232189817190063,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "blink",
        "injected_amplitude_uV": 30,
        "peak_to_peak_uV": 62.95309673289945,
        "rejected": false,
        "signal_sha256": "bfb4649fb17ba019e7660e01adff6100fc79b152984e7c8ea1e0a3839e2caf72",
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
            "alpha_fraction": 0.21471317461374623,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "blink",
        "injected_amplitude_uV": 100,
        "peak_to_peak_uV": 132.2805815470125,
        "rejected": false,
        "signal_sha256": "45dae42f09717582d464d4841e724c7fa8d3d8166567d1dc85439072637f4e8c",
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
            "alpha_fraction": 0.039499368801814934,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "blink",
        "injected_amplitude_uV": 250,
        "peak_to_peak_uV": 281.6866201124155,
        "rejected": true,
        "signal_sha256": "cf116e144ab4fe4a29a6651406ab713ecfdff4a8ddc327b257ca8587919674b7",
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
            "alpha_fraction": 0.7973260313595157,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "end_sample_exclusive": 96,
        "family": "muscle",
        "injected_amplitude_uV": 30,
        "peak_to_peak_uV": 72.55885636114562,
        "rejected": false,
        "signal_sha256": "6a6cb299e5f13a28c222540bacde0c575530492094c548ad141615945019ce2d",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.4733264206625342,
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
        "signal_sha256": "4aa22459f510993479d382b877b6585fccd1913aa7abbe3ebfa3aa4e81c796a3",
        "start_sample": 64
      },
      {
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.13191030996663075,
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
        "signal_sha256": "3f21ecba9f2b6f77f06b0c4dbf8b37f4b7f27e05be354404262aa6c0d92fa286",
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
            "alpha_fraction": 0.7097367289247111,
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
        "signal_sha256": "736066c592535213b1d77c1df0dd7ca13813ba255a9a8709943f75c44c763cf3"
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
        "signal_sha256": "b91102cd20cf6cd83c726b07aedaa16a34b74f764dfd0aa604345329149711e5"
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
            "alpha_fraction": 0.09383582634185214,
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
        "signal_sha256": "1d23810ce22c9f1e59dfb1d9c5b7e5434094e7dd70d9ad2a31ebfb3e8609597b"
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
        "signal_sha256": "274d10e063350d2b2bdf49948ed377c4410b7817b4f74116adad08a93339394f"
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
            "alpha_fraction": 0.34065651818765663,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.20734490653168958,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "82116ebf4b12c8695151083965df136427c0a75844bbeaecb16b6a5d6b221bfc"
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
            "alpha_fraction": 0.03849069412840763,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "8903a15acce7f7b6acc59fb516cee40b5a07c62edc5a3bf31e71330ddb2c23f2"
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
            "alpha_fraction": 0.7902553052017794,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "45377d4eca1ead50875a6c017c1705b40f020c324f06682a245ec3158bad05a2"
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
            "alpha_fraction": 0.4738489508599131,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.3218208744074872,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "1af30dc044b2c330aee7fd1c599f3cf26e444aeae5455ad625dbdd6092fbb24f"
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
        "signal_sha256": "ab4676474b89eb88b2811fffc14f6d94ae262bb05d40631fde024f91d446e86d"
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
            "alpha_fraction": 0.4990988163643566,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "d291ec431136d51a60c6ca2b71e681770316ba1a09f04b7872e67aaef4b4b427"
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
        "signal_sha256": "f7edb010fd4412869cadedd54ef792999070ec6b059e4aed3e294c50992b918b"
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
            "alpha_fraction": 0.09344125193882245,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.06639440374596478,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "955820224572b611e5adbd65428b0a25340a14fd2390361a05f6be4a7cafcee0"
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
            "alpha_fraction": 0.6972637944119517,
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
        "signal_sha256": "02b0eff51eb8ca0888a13e1287b347089a73bb15858d74583d6780efc8f207e8"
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
        "signal_sha256": "2b48c5bb366261766c30fb13003c126c688907dfc055fb364f790e2225aa4cbd"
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
        "signal_sha256": "37b43a06fb680e4c9c1538da0bd3392d644094f1d369ff0807bdd08b695d60ec"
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
        "signal_sha256": "3983bae2a540b2d979c904ea8934cdfb166f02e7ad29184865556087f57a77f6"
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
            "alpha_fraction": 0.3072870344855935,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "73ed082056b47f7db18fa3de359fa07199ed206fc92e4d96c09ac60a38408da0"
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
            "alpha_fraction": 0.0709963895024373,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "606b0c0248f052634b099f845ef013af39da1e9799c9d859b9d0149cae1c4719"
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
            "alpha_fraction": 0.4924898279295362,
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
        "signal_sha256": "b957c6097cf377ce730352ec2bb16063c0079745e1934cef6701f6f082a25a70"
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
            "alpha_fraction": 0.4924898279295362,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.23516143253957422,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.15111290412918188,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "0214c048cc2813287821f1b74a62892c93ebe81f468fee26473f23f25ea3c7c4"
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
            "alpha_fraction": 0.4924898279295362,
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
        "signal_sha256": "8f7ee5f6d2d08adddec5b1c22b545426701dcebe3d4a1ec769dfba353470ba8c"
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
            "alpha_fraction": 0.4924898279295362,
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
        "signal_sha256": "674f43aa8f6360b5c23e9139d7b329d297480d15f234817f1d90dd87fc910d33"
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
            "alpha_fraction": 0.4924898279295362,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.2670370852939584,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.1517895997139815,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "893090909cc315ef36d183ea885dd7ac897314f91f471b545e6e61e0b07d0734"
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
            "alpha_fraction": 0.4924898279295362,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07015311007702373,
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
        "signal_sha256": "a359f9c0e2687144881e8b07bdbfd4ce5b15a1d09d9beba319f57a4c45be8edc"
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
            "alpha_fraction": 0.4924898279295362,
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
            "alpha_fraction": 0.47515281717401936,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6729,
        "signal_sha256": "5fac3b4e9a15d3c7390e97b045cc9b16f8d89b21ea4367fd1c52b8419283c44d"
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
            "alpha_fraction": 0.4924898279295362,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.3940844472852368,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.26542519157782474,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "2595e987b0bbf380b0493d7e19feac848d3473540ac2b099a56a881b0e5ae047"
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
            "alpha_fraction": 0.4924898279295362,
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
            "alpha_fraction": 0.06968125572588472,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6729,
        "signal_sha256": "a637a57aaee0909cee2264e5854c2c0c9c893dd6c29d381e212224f1f578d9df"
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
            "alpha_fraction": 0.7103597473347436,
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
        "signal_sha256": "fe8765c056f6d133c14f3648049c236eab4446d93bd0089e066d54cb7e8d8c56"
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
        "signal_sha256": "a9401b96f758641c7973ddf7a18802392981c9c2bccfbaccfb798519470b18f3"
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
        "signal_sha256": "84f450e66f76c4307ddda7eda7d6dee33285542d7d8f7a104a90a2c93219a3c9"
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
        "signal_sha256": "e4c45f1cf869f276cf4c937463132b2613064321ef1f3f8d7693698914c1f0a5"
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
            "alpha_fraction": 0.33726155268969493,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.21095795812354914,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "b0fb948c6e912099bccd228e0ffbb1141a3cd2b48f6ed62109c627c610d3816f"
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
            "alpha_fraction": 0.03929562145978891,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "3af83df502776c4c1cd375c1d7167d1e29b41031706cff93a2d5695f3701a0fc"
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
            "alpha_fraction": 0.7861614017445964,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "4bdf36690cb8c8288f7a2f13d707909cb87598a0a4ee5978802a38b3802e70fc"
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
        "signal_sha256": "6edee2e7245cdadc8cf6f2b7d1f0d085133f10ac5611ef8dff2a392affab67d4"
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
            "alpha_fraction": 0.1303693824636388,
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
        "signal_sha256": "b9fd7272bc2ac812d9f4af77de0253da5d5adfd635eea43c29ad20ae10c36465"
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
            "alpha_fraction": 0.5368277774815515,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "0011691680328d7c02d48176d7c5a204652f857cc10fc21d08bb840272146eb1"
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
            "alpha_fraction": 0.17641113420569332,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "2d31a0d0e8f749f2a8d7972ea73b9b75ed3166d8973f923fa37eb78756c3df43"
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
        "signal_sha256": "c062011ca96847d6b341c9e316bdf0e7524b625a2f7e1d8ec311d2c932fbbe1f"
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
        "signal_sha256": "52403d45a3eaa93784dcd1243a91dbbb0a307e3a56e979bf5ac0bb77d5c97ab5"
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
            "alpha_fraction": 0.3004846407510827,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.1965450447845979,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "484d6ef14632441c0b8389ef364809a639c4c5c24bd3ab3fff2bbaf1cdb3acbd"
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
            "alpha_fraction": 0.038858336978525865,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "72d207b536d772abf455afbad454af7b5c9bf3a81ee4a2e31ecf4971115cc1bc"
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
            "alpha_fraction": 0.6875157576373626,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "c0f4c89dc72f193becc2fd96f83d8fa606c5b825df09c021ae18d101e9fbcb94"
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
        "signal_sha256": "1f9c996776bcb147a39eb0bae4f84b8af66e29b4224a70a8148acdb620c004c3"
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
            "alpha_fraction": 0.0730258319953948,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "0a6bbb1f7a0f4ef92474bfb4899323c731ac736938cc7e397521fad1c7cb2761"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
            "alpha_fraction": 0.48960376616352347,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.4284495707679817,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "caf6064d38f155a44d7a8120fd268eb9ed4ac61d37e68087cfd008e6f0065d11"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
            "alpha_fraction": 0.1675404126180472,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "c166bcf8c8bef04991d01701af40709a6ab8034e805548a73f4ff3a15c006602"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
            "alpha_fraction": 0.06756554798549683,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "fbd3ea01e2af8318d6a3442a28f6955bfb774c254fdae7368aad616dd835e089"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
            "alpha_fraction": 0.441651385619714,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6730,
        "signal_sha256": "deca279f054dbd234af4e5607c0437272129298a95f0c6c9fadc499afac9a8b2"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
            "alpha_fraction": 0.17401056417740632,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "2a94869c688dda94296370ef82ef88aab2ef73c35ebb472ed791af970bae5718"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
            "alpha_fraction": 0.0649334628815349,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.03865891165177685,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "c83c891eb28523f7b9c2382f2e948c9a88e71ac16d38b63285a33bc33015b5d9"
      },
      {
        "amplitude_uV": 30,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
        "signal_sha256": "a14a3362625a982a149848cfe23907a2575e78d8db027e08c12979f2456517e8"
      },
      {
        "amplitude_uV": 100,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
            "alpha_fraction": 0.3533091993444734,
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
        "signal_sha256": "e8caeff7b51c4c84e5f9bea7091762ac47e7050edf93b73e7049c0a027ce3ba2"
      },
      {
        "amplitude_uV": 250,
        "clean_diagnostic_spectra": [
          {
            "alpha_fraction": 0.596580003273155,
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
            "alpha_fraction": 0.1158759314621542,
            "peak_hz": 30,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.07313492598425168,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6730,
        "signal_sha256": "216a50471ac074e6efb1fb5d0d8eef1a2d46188c483b51b9a5f795454b3c6dac"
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
            "alpha_fraction": 0.9249970516378785,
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
        "signal_sha256": "df7ae702c3ae3d16e18968b519e60ef34bb8c719004cfa1f9381dc632ff5df04"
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
            "alpha_fraction": 0.9249970516378785,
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
            "alpha_fraction": 0.1763149036704162,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 2,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "65b0c4b3999842c8a83e4b73b9060b2220f0c7c99a2d27de206c334cbefa63a6"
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
            "alpha_fraction": 0.9249970516378785,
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
        "signal_sha256": "85abc0372ffa160b986a1040a86db55235ab165ffd0c2e551f07e2948e990150"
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
            "alpha_fraction": 0.9249970516378785,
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
        "signal_sha256": "a33ce7fdb24eb2741f10f835f3cfbab590b3f71e76dbec1813a4e174b9e38327"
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
            "alpha_fraction": 0.9249970516378785,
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
        "signal_sha256": "b9fcf4f2385be32ab9c98d90c9f668676978d10db8cc8c9be6b89dc640f11c45"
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
            "alpha_fraction": 0.9249970516378785,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.07644778167559779,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.03911437128120125,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "e6cf16198b1f61fa516df1f88d9ca802350d79debddecec8d8818f3f0e4de9d7"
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
            "alpha_fraction": 0.9249970516378785,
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
        "signal_sha256": "a393e879246d0e1a8b8c7cfd55b30a66f1ed7d07764b75359914f39afc82cbb2"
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
            "alpha_fraction": 0.9249970516378785,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "clean_rejected": false,
        "diagnostic_spectra": [
          {
            "alpha_fraction": 0.46412668144773467,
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
        "signal_sha256": "b43ab158657be5c30b60a8513ab49e8854fa3f0889e6f45dca740992461fe1ef"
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
            "alpha_fraction": 0.9249970516378785,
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
            "alpha_fraction": 0.07115370995541272,
            "peak_hz": 30,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 2,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "c87558896bc541a4241d8d2043ff0bb10a2432a7da428fa9b5d2768f13647528"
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
            "alpha_fraction": 0.5068015237870473,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "f417402bbdc05133207e511fa313e76e8361dc8a7a1b60b3e8ca13776f3b7073"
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
        "signal_sha256": "f8ec2bbf5f7557e6b2e6f8a778bdc776268da477b39e0da1ff440c27163ec6c3"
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
            "alpha_fraction": 0.06153676863650534,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "pulse",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "73af2153b70e616cbdc510fee2d51bddee11ef6e7916bbd587d8ef608d8ab301"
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
        "signal_sha256": "e100e2e6d91cbdf1cfd50e94e58d2353bd307a868971496e155eb8c6219d5a2a"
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
            "alpha_fraction": 0.3367760828739154,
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
        "signal_sha256": "1b1e13bc41c28e8cf15d1b077388268b2aa6ff6cb0c1f8956360588788a2ff98"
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
            "alpha_fraction": 0.040104646134469436,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "037174ec4321e26578bcb1fe360caaf7b3254d49cb92d2c6f2b661b6460e0273"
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
            "alpha_fraction": 0.7417288213861667,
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
        "signal_sha256": "8cc7a174b66ed799eb312e1bd16b7a3654e96aa2063ec03bcc8ffcb34d359436"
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
            "alpha_fraction": 0.42489389811985867,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.28748950655061783,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "a94766059e63f5083f5e6001b5154120fa81ae0433ed84b2683aaac9e93ba6d1"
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
            "alpha_fraction": 0.06963415366105512,
            "peak_hz": 29,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 8,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "7a2150f5f1b5aae5c9dbe12d80b5b1440618077a123eaf399ec6022dfe9b802f"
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
            "alpha_fraction": 0.5294589918394195,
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
        "signal_sha256": "ba3ac0f7e16faa0b3c05aaf29122d155d3c6403fa2c56b07954121cf35ffa04d"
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
            "alpha_fraction": 0.23971733749660837,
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
        "signal_sha256": "d14433fa242cce8ee6fbc62f0d2e5e5a6981b164001f2b88f5f7941c81b1b96b"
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
            "alpha_fraction": 0.0847277336495237,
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
        "signal_sha256": "030ea072643d5fe9533ec51be560227569b06d6456c897c944f47da1febd6ae9"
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
        "signal_sha256": "08185498d095719d4f8761c81dc87ad418b591884ac80f408bfa6afe7875b54c"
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
            "alpha_fraction": 0.3182238019356875,
            "peak_hz": 10,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.19703171322516905,
            "peak_hz": 2,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "ebc72c55406f3dd6fdff19ca54be33d1b17facad38ee267e2b75969cb693f66a"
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
            "alpha_fraction": 0.08719038696886831,
            "peak_hz": 1,
            "window": "rectangular"
          },
          {
            "alpha_fraction": 0.04605974767219524,
            "peak_hz": 1,
            "window": "hann"
          }
        ],
        "family": "blink",
        "noise_sd_uV": 16,
        "rejected": true,
        "seed": 6731,
        "signal_sha256": "a084c27db5238d3a1be45da6816f075f7a19e9c7134b34bdd8a749f4c5abdafc"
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
            "alpha_fraction": 0.45311925080648435,
            "peak_hz": 10,
            "window": "hann"
          }
        ],
        "family": "muscle",
        "noise_sd_uV": 16,
        "rejected": false,
        "seed": 6731,
        "signal_sha256": "4be319b6b136488be06af7b5913862365ea9321acbaf36e04aa4758f09c9ad1c"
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
        "signal_sha256": "5e953b82f7c0c4b8bd428b5d6fed210893a2814440b2bed8c0922c2baa949119"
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
        "signal_sha256": "ec2d175b4206ec75e8ed547badaa09ee4e960cc85b77083cc4cc32ea625e5e84"
      }
    ],
    "method": "Three predeclared noise seeds seed+5000..5002; paired base noise across nine teaching artifacts and matched clean comparator. Fixed rejection threshold, no tuning. Separate RNG from primary epochs. Descriptive finite scenario grid, not population sensitivity or clinical validation.",
    "paired_alpha_fraction_summary": [
      {
        "defined_pairs": 27,
        "family": "blink",
        "maximum": -0.06411328201022132,
        "mean_injected_minus_clean": -0.4656232708115021,
        "minimum": -0.8858826803566773,
        "window": "hann"
      },
      {
        "defined_pairs": 27,
        "family": "blink",
        "maximum": -0.04537764515613285,
        "mean_injected_minus_clean": -0.4276232436129959,
        "minimum": -0.8502855593804863,
        "window": "rectangular"
      },
      {
        "defined_pairs": 27,
        "family": "muscle",
        "maximum": -0.017337010755516857,
        "mean_injected_minus_clean": -0.3965709496224103,
        "minimum": -0.8538433416824658,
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
        "minimum": -0.8584868482110731,
        "window": "hann"
      },
      {
        "defined_pairs": 27,
        "family": "pulse",
        "maximum": -0.084657030233807,
        "mean_injected_minus_clean": -0.4627212366978526,
        "minimum": -0.8345617951857455,
        "window": "rectangular"
      }
    ],
    "stratified_alpha_fraction_summary": [
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.210349521029489,
        "mean_injected_minus_clean": -0.21430035674229828,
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
        "mean_injected_minus_clean": -0.09493993127146344,
        "minimum": -0.11526597267368316,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.7067268257654019,
        "mean_injected_minus_clean": -0.7090242374619085,
        "minimum": -0.7131565689980214,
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
        "maximum": -0.30712122022545646,
        "mean_injected_minus_clean": -0.343576080852334,
        "minimum": -0.3829067941159908,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.8755810381686838,
        "mean_injected_minus_clean": -0.8801051242704745,
        "minimum": -0.8858826803566773,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.7162042844848255,
        "mean_injected_minus_clean": -0.7266740305546859,
        "minimum": -0.7460972675544992,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.4580931857784303,
        "mean_injected_minus_clean": -0.4784396724643112,
        "minimum": -0.5182584466416204,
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
        "mean_injected_minus_clean": -0.11325159554538373,
        "minimum": -0.13199236250401547,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.04537764515613285,
        "mean_injected_minus_clean": -0.07358280071409207,
        "minimum": -0.09380201269694444,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.5809042912912595,
        "mean_injected_minus_clean": -0.5836023424787102,
        "minimum": -0.5880225463964455,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.48009783906311904,
        "mean_injected_minus_clean": -0.5001694641933074,
        "minimum": -0.5180318779247861,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.29589222013753896,
        "mean_injected_minus_clean": -0.32904577327378465,
        "minimum": -0.3502909872391732,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "blink",
        "maximum": -0.8467856374416194,
        "mean_injected_minus_clean": -0.8491159989681487,
        "minimum": -0.8502855593804863,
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
        "mean_injected_minus_clean": -0.5321367543858516,
        "minimum": -0.5378380876615765,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.12381642709531204,
        "mean_injected_minus_clean": -0.13243634140755348,
        "minimum": -0.14150672312609358,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.06811026461500858,
        "mean_injected_minus_clean": -0.09134439006765838,
        "minimum": -0.10848305869230412,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.017337010755516857,
        "mean_injected_minus_clean": -0.03919159829560979,
        "minimum": -0.051033682644141154,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.5922508578896043,
        "mean_injected_minus_clean": -0.59984524528603,
        "minimum": -0.610090327042624,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.4448288946940277,
        "mean_injected_minus_clean": -0.4646344135545963,
        "minimum": -0.47873866676117643,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.22706463635171148,
        "mean_injected_minus_clean": -0.2552383647239156,
        "minimum": -0.2869294036186333,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.8418725163305558,
        "mean_injected_minus_clean": -0.8470362963017395,
        "minimum": -0.8538433416824658,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.681119539677184,
        "mean_injected_minus_clean": -0.6937467814376539,
        "minimum": -0.7119297725376302,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.4228085722036515,
        "mean_injected_minus_clean": -0.4456651155269359,
        "minimum": -0.48378243230914547,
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
        "mean_injected_minus_clean": -0.06274352874727118,
        "minimum": -0.07514510055086776,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.020275711372981342,
        "mean_injected_minus_clean": -0.035835046334904454,
        "minimum": -0.0479347975178096,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.44868775707616915,
        "mean_injected_minus_clean": -0.45644266239017856,
        "minimum": -0.4626066596083495,
        "noise_sd_uV": 2,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.36098314794497977,
        "mean_injected_minus_clean": -0.38069173636126963,
        "minimum": -0.3919800238171758,
        "noise_sd_uV": 8,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "muscle",
        "maximum": -0.21390675045336344,
        "mean_injected_minus_clean": -0.23455220274609376,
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
        "mean_injected_minus_clean": -0.4810227977229853,
        "minimum": -0.48514755289005607,
        "noise_sd_uV": 16,
        "window": "rectangular"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.32188253401383093,
        "mean_injected_minus_clean": -0.32784828027475293,
        "minimum": -0.3341216987605089,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.24812782705147352,
        "mean_injected_minus_clean": -0.2507228672796311,
        "minimum": -0.2530171128152646,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.12027175574345955,
        "mean_injected_minus_clean": -0.12385432281156945,
        "minimum": -0.1284677875254155,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.7356177764916321,
        "mean_injected_minus_clean": -0.7405046019814284,
        "minimum": -0.7486821479674624,
        "noise_sd_uV": 2,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.5850244132878274,
        "mean_injected_minus_clean": -0.5967036585828448,
        "minimum": -0.6085444703273317,
        "noise_sd_uV": 8,
        "window": "hann"
      },
      {
        "amplitude_uV": 100,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.34137692380035434,
        "mean_injected_minus_clean": -0.3626140973808777,
        "minimum": -0.38937694567535,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 250,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.8461582138421442,
        "mean_injected_minus_clean": -0.8514835270656577,
        "minimum": -0.8584868482110731,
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
        "maximum": -0.42791374962258943,
        "mean_injected_minus_clean": -0.45482886242842446,
        "minimum": -0.4893518103079003,
        "noise_sd_uV": 16,
        "window": "hann"
      },
      {
        "amplitude_uV": 30,
        "defined_pairs": 3,
        "family": "pulse",
        "maximum": -0.21033507901034532,
        "mean_injected_minus_clean": -0.2126864699243711,
        "minimum": -0.2149243517513968,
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
        "maximum": -0.084657030233807,
        "mean_injected_minus_clean": -0.09886927962572754,
        "minimum": -0.1069762371096315,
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
        "mean_injected_minus_clean": -0.37448880278446856,
        "minimum": -0.37623795857776154,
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
        "maximum": -0.5115487914440379,
        "mean_injected_minus_clean": -0.5187598942611454,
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
      "hann_mean_alpha_fraction": 0.5445426197932012,
      "hann_mean_peak_hz": 10,
      "mean_alpha_fraction": 0.6285293325330541,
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
        "far_grid_fraction": 0.06283966699555599,
        "peak_hz": 10,
        "window": "rectangular"
      },
      {
        "absolute_peak_error_hz": 0.3000000000000007,
        "far_grid_fraction": 2.601673546983743e-05,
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
      "alpha_fraction": 0.4885445750964823,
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

Result SHA-256: `1d38d5275289e3e1ce92a8cf10dc41276419a655674d3c83476a4a8d0d6cb88e`
