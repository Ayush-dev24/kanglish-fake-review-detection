# Final technical audit

The isolated release reuses the existing FastAPI, scikit-learn and single-page frontend. Changes are confined to release preparation. The Phase 2–9 artifacts remain historical records.

| Observed defect | Release correction and evidence |
|---|---|
| Browser suite reported failures without a failing exit code and compared the null display against the wrong dash | Nonzero process exit and numerical checks for eligible scores |
| CSV splitting lost quoted text and skipped blank records | Quoting-aware parser, unique headers, equal-width validation, preserved blank cells and real CSV download comparison |
| Batch results and loading indicator remained hidden after their hidden class was removed | Corrected base CSS and tested visible export and loading during a delayed response |
| Empty state sat inside hidden results and file selection handled each change twice | Independent empty state, one change listener and keyboard-accessible native file input |
| Diagnostic review text travelled in URL and lacked a length bound | POST body validated with the same strict review schema and capped body reader |
| Standalone candidate token claimed neighboring Kannada context | Mapping reason reflects actual rule application |
| External fonts impaired offline startup and privacy | Local system font fallback. Chromium normal workflow produced no cross-origin requests |
| Previous results and mappings could remain visible for changed input | Cancel pending single-screen requests on edits and clear stale displays |
| Old launchers attempted installation during each startup and continued on errors | Explicit local installation, dependency checks, loopback bind and actionable port conflict |
| Incorrect model attribution, confusion counts and coverage interpretation | Phase 2 metrics recomputed from predictions and separated from exploratory comparisons |

The release serves one HTML document and fixed API routes. No filesystem browsing or dataset-serving handler is mounted. Access logging is disabled in the supplied launcher. Responses use no-store and no-referrer. Requests are processed in memory. User-supplied text is displayed as text in the normalization view. Data from a request are returned only in that request's diagnostic response. Browser or OS-level logs, downloaded exports and untrusted local software are outside the server's control. Use privately on a trusted local machine. This is a scoped interface and behavior audit.
