# Probabilities and selective screening

| model | brier | ece_10 | coverage | selective_accuracy |
|---|---|---|---|---|
| A | 0.1979 | 0.0594 | 0.1102 | 0.9074 |
| B | 0.1978 | 0.0611 | 0.1102 | 0.9074 |
| C | 0.1953 | 0.0465 | 0.1255 | 0.9106 |
| D | 0.1977 | 0.0613 | 0.1102 | 0.9074 |
| E | 0.2002 | 0.0682 | 0.0939 | 0.8913 |
| F | 0.2488 | 0.1357 | 0.0000 | — |
| G | 0.1951 | 0.0504 | 0.1255 | 0.9106 |
| H | 0.1989 | 0.0633 | 0.0980 | 0.8958 |
| nested_selected | 0.1961 | 0.0529 | 0.1214 | 0.8992 |

Threshold 0.80 was fixed before outer scoring. Inner validation margins fit regularized sigmoid calibrators; three posteriors are averaged. ECE uses ten equal-width probability bins. H's fixed pooling follows branch calibration. The saved Phase 2 character reference used sklearn sigmoid calibration and reached 91.48% selective accuracy at 17.96% coverage. Compare coverage alongside selective accuracy.
