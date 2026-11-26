# Frozen Model Policy

**Model:** gesis980-charlr-1.0.0  
**Artifact:** candidate.joblib  
**SHA-256:** FD27B7BDD88053B0B5AC9EDCA30059D7D9B277D5F1E27FEE9227110BC47286AC

## Permanent Restrictions

1. **GESIS-980 is the frozen reference research model.** No other model version supersedes it within this repository.

2. **Do not retrain or replace the frozen application candidate.** The model artifact and scoring module are read-only and must not be modified.

3. **Do not repeat completed model experiments unnecessarily.** Phases 1–6 results are preserved as historical reference.

4. **Do not merge expanded-model data into GESIS-980.** Expanded-model development occurs on `research/expanded-model` branch only.

5. **Keep future experimental work in separate workspaces.** New experiments must not modify the frozen reference.

6. **Do not overwrite historical results.** All Phase 1–6 experimental reports are preserved as-is.

7. **Human validation and independent evaluation remain pending.** Independent speaker validation is 0/980 rows completed.

## Model Integrity

The frozen model SHA-256 must be verified before any use:
```
Expected: FD27B7BDD88053B0B5AC9EDCA30059D7D9B277D5F1E27FEE9227110BC47286AC
```

## Insufficient Evidence Policy

The application's `insufficient_evidence` policy is preserved. Every input defaults to `insufficient_evidence` status. Diagnostic scores are only returned when input eligibility criteria are met. Null scores are never rendered as zero.

## Violations

Any violation of this policy invalidates research integrity. Corrections require re-verification of all hashes and re-approval by the project custodian.
