# Known Limitations — Phase 7–9

**Application:** Kanglish Review Veracity Research Application  
**Status:** Complete

## 1. Model Limitations

- Frozen model `gesis980-charlr-1.0.0` trained on 980 GESIS development reviews
- All 980 inputs are AI-assisted conversions of English smartphone reviews
- Performance on naturally authored Kanglish is unestablished
- Code mixing, dialect, unusual spelling may affect generalization
- No statistically established normalization benefit
- No transformer fine-tuning performed (MuRIL, XLM-R experiments did not show
  statistically established improvement over Character LR)

## 2. Input Limitations

- Max text length: 8000 characters per review
- Max batch size: 32 reviews
- Max request body: 262,144 bytes
- Every input has status `insufficient_evidence` by default
- Input heuristics conservatively suppress scores for many valid reviews
- Null scores returned for ineligible inputs (not 0)

## 3. Validation Limitations

- Independent Kannada-speaker validation: 0/980 rows completed
- Natural-Kanglish evaluation: not performed
- All reviewer judgment fields: blank (pending human review)
- Reserved GESIS 100 holdout: locked, never opened, never used
- Paired bootstrap intervals include zero for all model comparisons
- No statistically established improvement over Character LR

## 4. Application Limitations

- Localhost-only deployment (127.0.0.1)
- No authentication or authorization
- No rate limiting
- No persistent storage of results
- No HTTPS (local development only)
- All CSS and JS embedded in single HTML file
- No separate static asset files

## 5. Research Use Restrictions

- Results are experimental diagnostics only
- Do not establish whether a review is fraudulent
- Cannot substantiate accusations
- Not suitable for account actions
- Not suitable for purchase decisions
- Independent validation pending

## 6. Future Research Needed

- Independent natural-Kanglish evaluation
- Prospective threshold assessment
- External validation on independent populations
- Human speaker validation of normalization rules
- Dataset expansion to 3,088 reviews (separate, not integrated)

## 7. Files

- `app/deliverables/KNOWN_LIMITATIONS.md` — This document
