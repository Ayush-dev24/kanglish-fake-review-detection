# Final test results

The historical application independently passed the original 8 candidate tests, 18 extended backend tests and 9 Chromium scenarios. Those 35 passes did not exercise a completed CSV upload and download. The original harness also failed to propagate test failures to its process exit status.

| Released suite | Result |
|---|---|
| Frozen candidate contract | 8/8 passed |
| Extended backend suite, migrated diagnostic calls to POST | 18/18 passed |
| Model-unavailable, pipeline/calibration reproducibility and privacy regression tests | 3/3 passed |
| Both Windows launchers, conflict and shutdown integration | 2/2 passed |
| Original Chromium scenarios, strengthened numeric assertion and exit status | 9/9 passed |
| Additional browser workflow script | Passed |

There are 40 separately named tests/scenarios plus one end-to-end regression script. The latter checks keyboard navigation on six pages at 375, 768 and 1280 pixels, theme persistence, quoted multiline CSV and download, row alignment and nulls, invalid CSV, empty scores, loading and a simulated 503. Browser errors and off-origin requests were checked during the normal workflow. The single injected server-error response was expected. These are targeted accessibility checks, not a comprehensive conformance assessment.

Eight fresh full-page PNGs cover all six pages, a screening result and dark mode. Chromium 159.0.8154.6 and Playwright 1.65.2 exercised the actual local ASGI process. Both launcher formats started from an unrelated current directory, rejected a busy port and logged ASGI shutdown after a targeted console control event. Removing installed packages from the interpreter search path produced an actionable missing-dependency error. A fresh Windows x64 Python 3.14.4 environment installed all runtime and test pins from local wheels with --no-index. Starlette emitted a TestClient/httpx deprecation warning. Tests passed with the pinned versions.

Only the application suites are in scope. Historical training and dataset engineering suites were excluded from this release audit.
