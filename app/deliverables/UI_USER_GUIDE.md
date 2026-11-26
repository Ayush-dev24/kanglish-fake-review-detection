# UI User Guide — Phase 7–9

**Application:** Kanglish Review Veracity Research Application  
**Status:** Complete

## 1. Getting Started

1. Run `start_app.bat` or `start_app.ps1` from the `app/` directory
2. The backend starts on http://127.0.0.1:8000
3. The frontend opens automatically in your default browser
4. Use the navigation buttons at the top to switch between pages

## 2. Pages

### Overview Dashboard

Shows model version (gesis980-charlr-1.0.0), dataset size (980 reviews),
Macro F1 (0.6980), and ROC-AUC (0.7763). Includes a quick screening box for
testing a single review without navigating to the screening page.

### Review Screening

Enter a Kanglish review (Roman script, Kannada-English code-mixed) and click
"Screen Review" to get diagnostic scores:
- **Fake-like:** Probability the review matches source-designated deceptive patterns
- **Genuine-like:** Probability the review matches source-designated genuine patterns
- **Confidence:** Calibrated confidence score (0–1)

Scores of `—` indicate the input was ineligible for diagnostic scoring.
Check "Abstention reasons" for details. Use the "Original vs Normalized"
comparison to see how text normalization affected the input.

### Batch Screening

Upload a CSV file with one review per row. Select the text column containing
review text. Maximum 32 reviews per batch. Results are displayed in a table
and can be exported as CSV.

### Model Evaluation

Shows verified Phase 2 development metrics: accuracy, balanced accuracy,
macro F1, ROC-AUC, PR-AUC, Brier score, coverage, and selective accuracy.
Includes confusion matrix, model comparison table, spelling robustness,
and transliteration ablation results.

### Dataset & Research

Shows aggregate dataset information: 980 total reviews (490 genuine, 490 fake),
900 recorded groups. Includes dataset provenance (GESIS, MIT license),
human-validation status, and known limitations.

### Methodology

Technical details of text preprocessing, classifier configuration,
group-aware evaluation, confidence calibration, abstention policy,
and veracity vs authorship distinction.

## 3. Important Disclaimers

- Results are **experimental research diagnostics only**
- Scores do **not** establish whether a review is fraudulent
- Independent validation is **pending**
- Cannot substantiate accusations, account actions, or purchase decisions
- All 980 training reviews are AI-assisted conversions of English reviews
- Performance on naturally authored Kanglish is unestablished

## 4. Theme & Accessibility

- Toggle dark/light theme with the sun/moon button in the header
- Theme preference is saved in localStorage
- Skip-to-content link available for keyboard navigation
- All interactive elements have visible focus indicators

## 5. Files

- `app/frontend/index.html` — Complete frontend application
- `app/start_app.bat` — Windows batch launcher
- `app/start_app.ps1` — Windows PowerShell launcher
- `app/screenshots/` — Application screenshots
