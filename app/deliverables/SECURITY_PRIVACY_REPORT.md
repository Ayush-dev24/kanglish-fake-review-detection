# Security & Privacy Report — Phase 7–9

**Application:** Kanglish Review Veracity Research Application  
**Status:** Complete

## 1. Data Handling

### Input Data
- User-submitted review text is processed locally
- No data is stored persistently (no database, no file writes)
- No data is transmitted to external services
- Requests are limited to 262,144 bytes body size
- Text length limited to 8000 characters per review

### Output Data
- Screening scores returned in API response
- No logging of review content
- No audit trail of inputs or outputs
- Batch results available only during the session

## 2. Authentication & Authorization

- No authentication required (localhost-only application)
- No user accounts or sessions
- No role-based access control
- All endpoints accessible on localhost

## 3. Network Security

- Binds to 127.0.0.1 only (localhost, not exposed to network)
- No HTTPS (local development only)
- No CORS configuration (same-origin only)
- No external API calls

## 4. Model Security

- Frozen model artifact (`candidate.joblib`) loaded from disk
- SHA-256 hash verified before loading (`fd27b7bd...`)
- `screening.py` module is read-only
- No model updating or retraining capability
- No adversarial input sanitization beyond length limits

## 5. Privacy Considerations

### Personal Data
- Review text may contain user-generated content
- No personally identifiable information (PII) is collected or stored
- No cookies, localStorage, or tracking used by the backend
- Frontend uses localStorage only for theme preference

### Data Retention
- Zero data retention (stateless backend)
- No logs of review content
- No database or persistent storage

## 6. Research Use Only

- Results are experimental diagnostics
- Cannot substantiate accusations or account actions
- Not suitable for purchase decisions
- Independent validation pending
- All 980 training reviews are AI-assisted conversions

## 7. Known Limitations

- No rate limiting on API endpoints
- No input content filtering beyond length limits
- No encryption of data in transit (localhost only)
- No secure deletion of in-memory data after processing

## 8. Files

- `app/backend/api.py` — Backend with security middleware
- `app/deliverables/SECURITY_PRIVACY_REPORT.md` — This document
