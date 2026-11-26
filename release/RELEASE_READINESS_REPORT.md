# Release readiness

GESIS980_Research_Application_v1.0.0 is prepared for private Windows x64 local research use. The ZIP contains the pinned model and scorer, FastAPI adapter, same-origin frontend, two launchers, runtime and audit dependencies as wheels, automated checks, aggregate metrics and eight screenshots. A manifest records every payload file's byte size and SHA-256. The external archive checksum covers the manifest itself. Verify before loading the serialized model.

The startup path uses only the extraction directory and Python environment. A virtual environment can be installed offline from the bundled wheels. No datasets, original reviews, prediction rows, experimental checkpoints, browser binaries, credentials, provenance exports or unrelated models are bundled. Python and, for optional browser tests, matching Chromium must already be available or installed separately.

The reliable outputs for integration are the response schema, nullable diagnostic fields, model version and mandatory abstention status. Future dependency upgrades require full retesting. Additional operating systems, browsers, screen-reader workflows and prospective natural-language validation remain outside the verified scope. See HUMAN_VALIDATION_PENDING.md for the research team's next steps.
