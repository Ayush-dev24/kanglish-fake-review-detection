# Compute and checkpoint availability

| encoder | encoding_and_setup_seconds | total_seconds | peak_mib |
|---|---|---|---|
| minilm | 106.6773 | 139.5252 | 691.2100 |
| muril | 565.1612 | 603.4197 | 1030.4800 |
| xlmr | 554.6463 | 593.2968 | 1166.7300 |

CPU-only frozen extraction with three torch threads, batch 12, 128 tokens and deduplication across views. Peak process working set in MiB is a lifetime high-water mark. Per-fold tuning and calibration times are in folds.csv. MuRIL lists 953 MB PyTorch weights plus 3.16 MB vocab (Apache-2.0). XLM-R base lists 1.12 GB safetensors plus tokenizer files (MIT). Neither checkpoint was cached; DNS lookup for huggingface.co failed. No full fine-tuning attempted.

[MuRIL files](https://huggingface.co/google/muril-base-cased/tree/main) · [XLM-R files](https://huggingface.co/FacebookAI/xlm-roberta-base/tree/main)
