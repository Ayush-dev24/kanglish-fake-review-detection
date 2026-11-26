# Test Results — Phase 7–9

**Application:** Kanglish Review Veracity Research Application  
**Status:** Complete

## 1. Backend Unit Tests

### Phase 6 Tests (8 tests) — ALL PASS
Location: `app/backend/test_candidate.py`

| Test | Result |
|------|--------|
| test_hash_before_load | PASS |
| test_metadata | PASS |
| test_scores | PASS |
| test_unfamiliar_text | PASS |
| test_input_limits_and_redaction | PASS |
| test_no_input_rewriting | PASS |
| test_batch_order | PASS |
| test_guards | PASS |

### Extended Tests (18 tests) — ALL PASS
Location: `app/tests/test_backend.py`

| Test | Result |
|------|--------|
| test_health_ready | PASS |
| test_model_info_threshold | PASS |
| test_research_metrics_structure | PASS |
| test_normalization_endpoint_exists | PASS |
| test_normalization_detects_changes | PASS |
| test_normalization_no_changes | PASS |
| test_normalization_token_tags | PASS |
| test_no_private_endpoints | PASS |
| test_batch_preserves_order | PASS |
| test_screen_preserves_original_text | PASS |
| test_end_to_end_valid_review | PASS |
| test_end_to_end_mixed_script | PASS |
| test_end_to_end_english_only | PASS |
| test_end_to_end_empty_input | PASS |
| test_independent_validation_pending | PASS |
| test_no_null_as_zero | PASS |
| test_413_payload_too_large | PASS |
| test_422_invalid_request | PASS |

## 2. Browser Tests (Playwright)

### All 9 Tests — PASS
Location: `app/tests/test_browser.py`

| Test | Result |
|------|--------|
| Navigation between all 6 pages | PASS |
| Screening — valid input produces scores | PASS |
| Screening — empty input shows error | PASS |
| Screening — clear works | PASS |
| Batch — UI elements present, button disabled | PASS |
| Evaluation — metrics and comparison table | PASS |
| Dataset — aggregate information displayed | PASS |
| Methodology — technical content displayed | PASS |
| Responsive design — all viewport sizes | PASS |
| Dark theme toggle | PASS |
| Accessibility — skip link and lang attribute | PASS |

## 3. Test Coverage

- Endpoint availability: `/health`, `/model-info`, `/research-metrics`, `/normalization-diagnostic`, `/screen`, `/screen-batch`
- Error handling: 413 (payload too large), 422 (invalid request)
- Null score handling: Never rendered as 0
- Input validation: Empty text, length limits, batch size limits
- Model integrity: Hash verification before load
- Batch ordering: Results preserve input order
- Independent validation: All results include `independent_validation_pending`

## 4. Screenshots

8 screenshots captured in `app/screenshots/`:
- 01-dashboard.png through 06-methodology.png (one per page)
- 07-screening-result.png (screening with scores)
- 08-dark-theme.png (dark theme variant)

## 5. How to Run Tests

```powershell
# Backend unit tests
cd app\backend
python -m unittest test_candidate -v

# Extended backend tests
cd app\tests
python -m unittest test_backend -v

# Browser tests (requires backend running on port 8000)
python test_browser.py
```
