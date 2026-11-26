# Kilo Auto Free handoff

## Scope

Use model `kilo-auto/free` in VS Code or `kilo run -m kilo/kilo-auto/free`. Open an isolated working copy containing only this file, `IMPLEMENTATION_PLAN.md`, the four Phase 1 Python files and their synthetic fixture output if needed. Supply no private reviews, reserved identifiers, data credentials or research-team records to the model. The CLI was found inside the VS Code extension and started in an isolated temporary directory. The initial fixture-only request returned no completion and was stopped. There is no delegated change to merge.

## Paste into Kilo

Implement the synthetic tasks below in the Phase 1 working copy. The target is fake/genuine. Preserve the interfaces and seed in phase1.py. Read IMPLEMENTATION_PLAN.md. Use Python standard library and existing scikit-learn dependencies. Work locally with synthetic inputs only. Do not open the parent project, discover data files, run network requests or install dependencies. Do not approve data rights, decide label compatibility, adjust acceptance thresholds, touch frozen models/baselines, or use GESIS reserved, D or STAR-IL.

1. Add `tests/test_intake.py` using synthetic temporary files. Cover duplicate IDs, parse errors, invalid labels, missing paired text and group IDs, unknown source, unresolved rights, unexpected fingerprint, prohibited source role, external path or alias, and refusal before an input open. Patch file-open or supply a sentinel for denial-path tests.
2. Extract `grouping.py` and `splits.py` only where responsibilities differ. Preserve existing new scaffold behavior and add synthetic cases for transitive links, cross-source duplicate purging, conflicting exact labels, single-class group layouts, deterministic row-order handling and group-stratification fallback. Emit stable components and report reasons for quarantined rows. Add `tests/test_grouping.py` and `tests/test_splits.py`.
3. Implement `report.py` and `tests/test_reports.py`. Read reference smoke predictions and manifests. Generate per-fold and macro summaries, source support, missing metrics, paired raw/normalized comparisons, and synthetic errors. Label every row synthetic, preserve fake as positive, and reproduce confusion matrices from predictions. Track timings separately for selection and final fit. Add explicit status rows for all blocked real scenarios.
4. Create the paired GESIS-only versus pooled fitting pattern with renamed synthetic source keys and the same evaluation IDs. Include a cross-source link in the synthetic test so exclusion is tested and observed. Hold any synthetic Restaurant C rows out of every fit, including inner fit and diagnostics. Fit feature transforms only on each training partition.
5. Add tests for run-ID/path denial, existing-output refusal, reproducible manifests, score orientation for SVM and NB, sentiment diagnostic isolation and verified frozen metrics using only dummy snapshots inside the isolated workspace. Leave the real intake gated.
6. Return a file list, exact commands, test counts, manifest digest and any incomplete test. Flag methodological questions for Codex. Do not substitute accuracy from synthetic fixtures for research results.

## Automated acceptance

| Check | Pass condition |
|---|---|
| Intake | Pending rights or denylisted source fails before review bytes are opened, including directory alias and malformed manifest cases. |
| Pairing | A review has the same row ID in all views and one role per partition. |
| Cross-source leakage | Source transfer has zero overlapping components and any affected training rows are counted and removed. |
| Evaluation integrity | Each expected candidate has one and only one out-of-fold prediction per evaluation row, all inner indices stay inside outer training, and a unique evaluation token is absent from fitting vocabulary. |
| Fair augmentation | GESIS-only and pooled comparisons evaluate identical anchored GESIS rows. Restaurant C is absent from every fit. |
| Report integrity | Metrics match predictions, confusion cells sum to support, undefined metrics are blank with a reason, and synthetic rows remain visibly labeled. |
| Reproducibility | The same seed, manifest and input hash reproduce split IDs. A reused output path fails before writing. |
| Performance | Reports include units and indicate absent telemetry. Smoke test stays on CPU, single numerical thread, with zero downloads. |

Run the commands below from the Phase 1 working copy. If using the original parent snapshot, run frozen verification as a separate Codex-owned step.

```powershell
python -B phase1.py --synthetic --run-id kilo-smoke-v1
python -B -m unittest discover -s . -p "test_*.py" -v
```
