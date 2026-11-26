# Backend Completion Report — Phase 7–9

**Application:** Kanglish Review Veracity Research Application  
**Model:** gesis980-charlr-1.0.0 (frozen Character TF-IDF + Logistic Regression)  
**Backend:** FastAPI, Python 3.14  
**Status:** Complete

## 1. Overview

The backend implements a FastAPI service that wraps the frozen `screening.py` module
(read-only, from Phase 6) and exposes REST endpoints for review screening, batch
screening, model information, research metrics, and normalization diagnostics.

## 2. Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Service readiness and model version |
| `/model-info` | GET | Model metadata, target, threshold |
| `/research-metrics` | GET | Phase 2 development metrics from metrics.json |
| `/normalization-diagnostic` | GET | Token-level normalization analysis |
| `/screen` | POST | Single-review screening with diagnostic scores |
| `/screen-batch` | POST | Batch screening (1–32 reviews) |

## 3. Model Integrity

- Frozen model artifact: `experiments/phase6_v1/candidate.joblib`
- SHA-256: `fd27b7bdd88053b0b5ac9edca30059d7d9b277d5f1e27fee9227110bc47286ac`
- Hash verified before load (`test_hash_before_load`)
- Model loaded once at startup via FastAPI lifespan
- `screening.py` module is read-only and not modified

## 4. Input Guards

- Max text length: 8000 characters per review
- Max batch size: 32 reviews
- Max request body: 262,144 bytes (413 if exceeded)
- Extra fields forbidden (Pydantic `extra="forbid"`)
- Strict string type for text field

## 5. Test Results

### Phase 6 Tests (8 tests) — ALL PASS
`test_hash_before_load`, `test_metadata`, `test_scores`, `test_unfamiliar_text`,
`test_input_limits_and_redaction`, `test_no_input_rewriting`, `test_batch_order`,
`test_guards`

### Extended Tests (18 tests) — ALL PASS
Includes all Phase 6 tests plus:
- `test_health_ready`, `test_model_info_threshold`, `test_research_metrics_structure`
- `test_normalization_endpoint_exists`, `test_normalization_detects_changes`
- `test_normalization_no_changes`, `test_normalization_token_tags`
- `test_no_private_endpoints`, `test_batch_preserves_order`
- `test_screen_preserves_original_text`, `test_end_to_end_valid_review`
- `test_end_to_end_mixed_script`, `test_end_to_end_english_only`
- `test_end_to_end_empty_input`, `test_independent_validation_pending`
- `test_no_null_as_zero`, `test_413_payload_too_large`, `test_422_invalid_request`

## 6. Files

- `app/backend/api.py` — Extended FastAPI application
- `app/backend/screening.py` — Frozen scoring module (read-only, from Phase 6)
- `app/backend/candidate.joblib` — Frozen model artifact
- `app/backend/metrics.json` — Phase 2 development metrics
- `app/backend/MODEL_MANIFEST.json` — Model manifest
- `app/backend/requirements.txt` — Python dependencies
- `app/backend/test_candidate.py` — Phase 6 test suite
- `app/tests/test_backend.py` — Extended test suite

## 7. Known Limitations

- Null scores are returned as `null` (not 0) — frontend renders as `—`
- Every input has status `insufficient_evidence` by default
- Independent validation pending for all scores
- Cannot substantiate accusations or account actions
