# Routine execution

Kilo Auto Free was started for a fixture-only regression-test task. No completed work was returned. Codex ran the experiment and tests locally.

From experiments/phase3_v1, run the following once the official snapshots are accessible. Keep the directory inside the project so Phase 2 code and partitions resolve. Install the dependencies used by Phase 2 plus PyTorch and transformers. Use tokenizer files from the same revision as the weights.

```powershell
python -B experiment.py muril C:\models\muril-base-cased
python -B experiment.py xlmr C:\models\xlm-roberta-base
python -B reports.py
python -B -m unittest discover -p test_phase3.py -v
```

For MiniLM reproduction use the same command with minilm and the snapshot recorded in minilm/manifest.json, from a clean versioned workspace. Existing experiment directories are protected against overwrite. A successful encoder run produces predictions.csv, folds.csv and manifest.json. Check 980 unique predictions per configuration, unchanged partition digest, inner-fold group isolation, positive-class score orientation and paired changed-subset support of 680. Return wall time, peak process working set, and failed commands. reports.py regenerates the five named Phase 2 documents in place and retains copies under phase2_reports. Send scientific interpretation and checkpoint identity checks to Codex.
