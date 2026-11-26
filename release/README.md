# GESIS-980 local research application 1.0.0

Screen original Romanized Kannada-English smartphone reviews for patterns associated with GESIS source veracity labels. Every screening response returns `insufficient_evidence`. The normalization display is a separate diagnostic.

## Install on Windows x64

Extract the entire ZIP into a writable folder. Open PowerShell in the folder containing this README. Use 64-bit CPython 3.14.4. The included wheels match this platform. Review the outer SHA-256 before extraction and run these commands once.

```powershell
py -3.14 verify_release.py
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index --find-links wheels -r backend/requirements.txt
.\start_app.bat
```

Open http://127.0.0.1:8000/ in a local browser. Ctrl+C stops the service. For an occupied port use `.\start_app.bat --port 8010` and open port 8010. PowerShell users can also run `powershell -NoProfile -ExecutionPolicy Bypass -File .\start_app.ps1 --port 8010`. Both launchers prefer the adjacent virtual environment, then Python on PATH. Launching never installs anything. A failed dependency check prints the package and required version. A failed model integrity check makes health and screening unavailable. Restore the exact release bytes and restart.

## Use the six pages

Overview shows historical development metrics. Review Screening accepts up to 8,000 characters and shows the operational status alongside any eligible diagnostic scores. Batch Screening accepts a UTF-8 CSV up to 1 MiB with a header and 1–32 records. Choose the text column. Quoted commas, quoted newlines and empty review cells retain their row positions. Export downloads scores, status and reasons in input order. The three remaining pages describe evaluation, dataset provenance and methodology.

## HTTP contract

| Method | Path | Input and output |
|---|---|---|
| GET | /health | Readiness and version, HTTP 503 if the model is unavailable |
| GET | /model-info | Version, source-veracity target, threshold and operational flag |
| GET | /research-metrics | Aggregate Phase 2 grouped development results |
| POST | /screen | JSON object with a string `text`. Returns fake_like, genuine_like, calibrated_confidence, diagnostic_direction, status, version, validation and reasons |
| POST | /screen-batch | Object with `reviews`, an ordered array of 1–32 text objects. Returns one result per element |
| POST | /normalization-diagnostic | Same text object. Returns input, tentative normalized view and mappings for only the submitted review |

Invalid schema returns 422 and oversized bodies above 262,144 bytes return 413. A batch with an invalid schema fails as a whole. A valid but ineligible input receives HTTP 200 and null scores. The client displays these as a dash. A score-bearing result still abstains. Use the POST body for text. The service binds only to loopback. Browser preferences store only the theme. Exported CSVs remain under the user's control.

## Rerun verification

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s backend -p test_candidate.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -p test_backend.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -p test_release.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -p test_launchers.py
.\.venv\Scripts\python.exe -m pip install --no-index --find-links wheels -r requirements-audit.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe tests/run_browser.py
```

Chromium is needed only for browser tests. The browser download may require internet on a new machine. An existing matching Playwright installation can be selected through PLAYWRIGHT_BROWSERS_PATH. Running the capture script replaces screenshots in that working copy. Keep the original ZIP for byte-for-byte verification. Other operating systems and Python versions were outside the portability test.
