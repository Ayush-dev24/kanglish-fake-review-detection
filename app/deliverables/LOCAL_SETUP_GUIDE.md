# Local Setup Guide — Phase 7–9

**Application:** Kanglish Review Veracity Research Application  
**Platform:** Windows  
**Status:** Complete

## 1. Prerequisites

- Python 3.8 or later (Python 3.14 tested)
- pip (Python package manager)
- Windows 10 or 11

## 2. Installation

### Option A: Using the batch launcher (recommended)

1. Open Command Prompt or PowerShell
2. Navigate to `C:\Users\AYUSH K\Downloads\kanglish_model\app\`
3. Run: `start_app.bat`

### Option B: Using PowerShell

1. Open PowerShell
2. Navigate to `C:\Users\AYUSH K\Downloads\kanglish_model\app\`
3. Run: `.\start_app.ps1`

### Option C: Manual setup

1. Navigate to `app/backend/`
2. Install dependencies: `pip install -r requirements.txt`
3. Start server: `python -m uvicorn api:app --host 127.0.0.1 --port 8000`
4. Open browser to: `http://127.0.0.1:8000`

## 3. Dependencies

| Package | Purpose |
|---------|---------|
| fastapi | Web framework |
| uvicorn | ASGI server |
| scikit-learn | Model loading and scoring |
| numpy | Numerical operations |
| scipy | Scientific computing |
| joblib | Model serialization |
| httpx | HTTP client (testing) |

## 4. Verification

After starting the application, verify:

1. Backend health: `http://127.0.0.1:8000/health` returns `{"status": "ready"}`
2. Frontend loads: `http://127.0.0.1:8000/` shows the dashboard
3. All 6 navigation buttons work
4. Screening produces results for valid Kanglish input

## 5. Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 8000 in use | Change port in start script or stop existing process |
| Python not found | Install Python and add to PATH |
| Dependencies missing | Run `pip install -r requirements.txt` manually |
| API calls fail | Ensure backend is running on port 8000 |
| Frontend not loading | Check browser console for errors |

## 6. Directory Structure

```
app/
├── backend/
│   ├── api.py
│   ├── screening.py
│   ├── candidate.joblib
│   ├── metrics.json
│   ├── MODEL_MANIFEST.json
│   ├── requirements.txt
│   └── test_candidate.py
├── frontend/
│   └── index.html
├── tests/
│   ├── test_backend.py
│   ├── test_browser.py
│   └── capture_screenshots.py
├── screenshots/
│   ├── 01-dashboard.png
│   ├── 02-screening.png
│   ├── 03-batch.png
│   ├── 04-evaluation.png
│   ├── 05-dataset.png
│   ├── 06-methodology.png
│   ├── 07-screening-result.png
│   └── 08-dark-theme.png
├── deliverables/
├── start_app.bat
└── start_app.ps1
```

## 7. Model Integrity

The frozen model `candidate.joblib` (SHA-256: `fd27b7bd...`) is read-only and must
not be retrained or replaced. The `screening.py` module is also read-only.
