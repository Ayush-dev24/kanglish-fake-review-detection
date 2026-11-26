# Paired differences against saved Phase 2 character LR

| model | macro_f1 | f1_lo | f1_hi | delta_vs_char | delta_lo | delta_hi |
|---|---|---|---|---|---|---|
| A | 0.7000 | 0.6687 | 0.7298 | 0.0020 | 0.0000 | 0.0053 |
| B | 0.6990 | 0.6685 | 0.7285 | 0.0010 | -0.0020 | 0.0050 |
| C | 0.6959 | 0.6646 | 0.7261 | -0.0020 | -0.0115 | 0.0074 |
| D | 0.7010 | 0.6701 | 0.7315 | 0.0031 | -0.0010 | 0.0077 |
| E | 0.7010 | 0.6710 | 0.7298 | 0.0031 | -0.0032 | 0.0097 |
| F | 0.6378 | 0.6068 | 0.6673 | -0.0602 | -0.0956 | -0.0240 |
| G | 0.6939 | 0.6628 | 0.7241 | -0.0041 | -0.0134 | 0.0053 |
| H | 0.7000 | 0.6687 | 0.7305 | 0.0020 | -0.0017 | 0.0064 |
| nested_selected | 0.7000 | 0.6680 | 0.7298 | 0.0020 | -0.0049 | 0.0091 |

2,000 paired multinomial group resamples with seed 42 give percentile 95% intervals. Each replicate preserves the observations in a sampled group. These conditional development intervals omit retraining variability and have no multiple-comparison adjustment. Results are exploratory.

## Within-phase paired contrasts

| contrast | delta | lower | upper |
|---|---|---|---|
| B minus A | -0.0010 | -0.0047 | 0.0021 |
| E minus D | -0.0000 | -0.0052 | 0.0054 |
| C minus A | -0.0041 | -0.0133 | 0.0052 |
| G minus D | -0.0071 | -0.0163 | 0.0020 |
| H minus A | -0.0000 | -0.0029 | 0.0031 |
