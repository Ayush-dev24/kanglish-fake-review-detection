# Local commands

From the project root, enter the versioned workspace.

```powershell
cd experiments/phase2_v1
python -B -m unittest discover -p test_phase2.py -v
python -B predict.py run_fixture_v2 --text "Battery tumba chennagide"
python -B predict.py run_fixture_v2 --batch reviews.txt
```

Batch input is UTF-8 with one review per line. Output is JSON Lines. Only load your own trusted model and manifest together. SHA-256 detects changes against the supplied manifest.

For a fresh synthetic reproduction, copy the Phase 2 source and configuration into an empty workspace and run `python -B train.py fixture`. The runner refuses an existing run directory. A failed run can be retained for diagnosis and retried in a fresh version. Python and dependency versions are recorded in the handoff.

After the custodian records affirmative local academic training rights for the exact GESIS material, update the existing Phase 1B gate with the supporting authorization reference, upstream revision, source eligibility LOCAL_TRAINING_APPROVED, local_training_authorized true, and a consistent real_data_training_permitted true. These permissions apply only to the named source. Public distribution may remain pending. The runner reads the sibling Phase 1B gate and the original project restore path.

```powershell
python -B train.py gesis
python -B predict.py run_gesis_v2 --text "Battery tumba chennagide"
```

For a later frozen-encoder experiment, pass `--checkpoint C:\models\muril-base-cased` or a separate trusted local XLM-R directory to the same training command. Use distinct checkpoint directory names and retain the original directory at inference. Run on approved computing resources after budgeting a forward-pass test.
