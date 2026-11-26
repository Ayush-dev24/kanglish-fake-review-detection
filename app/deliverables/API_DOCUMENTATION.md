# API Documentation — Phase 7–9

**Application:** Kanglish Review Veracity Research Application  
**Backend:** FastAPI  
**Base URL:** http://127.0.0.1:8000  
**Status:** Complete

## 1. Authentication

No authentication is required. The application is designed for local, research-only
use. All endpoints are publicly accessible on localhost.

## 2. Endpoints

### GET /health

Returns service readiness and model version.

**Response:**
```json
{
  "status": "ready",
  "model_version": "gesis980-charlr-1.0.0"
}
```

### GET /model-info

Returns model metadata including target, operational decision flag, and threshold.

**Response:**
```json
{
  "model_version": "gesis980-charlr-1.0.0",
  "target": "source_review_veracity",
  "operational_decisions_enabled": false,
  "threshold": 0.8
}
```

### GET /research-metrics

Returns Phase 2 out-of-fold development metrics from `metrics.json`.

**Response:**
```json
{
  "macro_f1": 0.698,
  "roc_auc": 0.7763,
  "brier": 0.1933,
  "coverage_at_0.80": 0.1796,
  "selective_accuracy": 0.9148,
  "n": 980
}
```

### GET /normalization-diagnostic

Returns token-level normalization analysis for a given text.

**Query Parameters:**
- `text` (string, required): The review text to analyze

**Response:**
```json
{
  "model_version": "gesis980-charlr-1.0.0",
  "input_text": "Battery tumba chennagide",
  "normalized_text": "Battery tumba chennagide",
  "total_tokens": 5,
  "changed_tokens": 0,
  "tokens": [
    {
      "original": "Battery",
      "normalized": null,
      "tag": "english",
      "reason": "protected lexicon",
      "changed": false
    }
  ]
}
```

### POST /screen

Screens a single Kanglish review for source-designated review veracity.

**Request Body:**
```json
{
  "text": "Battery tumba chennagide aadre camera quality swalpa kadime ide."
}
```

**Constraints:**
- `text`: Required string, max 8000 characters
- No extra fields allowed

**Response:**
```json
{
  "model_version": "gesis980-charlr-1.0.0",
  "status": "insufficient_evidence",
  "diagnostic_direction": "genuine_like",
  "fake_like": 0.3920,
  "genuine_like": 0.6080,
  "calibrated_confidence": 0.6080,
  "input_validation": {
    "eligible_for_diagnostic_score": true
  },
  "abstention_reasons": []
}
```

**Notes:**
- `fake_like` and `genuine_like` may be `null` if ineligible
- `calibrated_confidence` may be `null` if ineligible
- Null scores are never rendered as 0 by the frontend
- Every input has status `insufficient_evidence`

### POST /screen-batch

Screens multiple Kanglish reviews in a single request.

**Request Body:**
```json
{
  "reviews": [
    { "text": "Review 1 text" },
    { "text": "Review 2 text" }
  ]
}
```

**Constraints:**
- `reviews`: Required array, 1–32 items
- Each item: `{ "text": string }`, max 8000 characters

**Response:** Array of screening result objects (same schema as `/screen`)

## 3. Error Responses

### 413 Payload Too Large

Returned when request body exceeds 262,144 bytes.

```json
{ "error": "payload_too_large" }
```

### 422 Unprocessable Entity

Returned for invalid request structure or limit violations.

```json
{ "error": "invalid_request" }
```

## 4. Middleware

- `BodyLimit`: Enforces 262,144 byte request body limit on POST requests
- Request validation errors caught and returned as 422

## 5. Model Version

- Version: `gesis980-charlr-1.0.0`
- Source: `experiments/phase6_v1/candidate.joblib`
- SHA-256: `fd27b7bdd88053b0b5ac9edca30059d7d9b277d5f1e27fee9227110bc47286ac`

## 6. Files

- `app/backend/api.py` — FastAPI application source
