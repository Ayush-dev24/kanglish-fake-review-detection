# Third-party assets and workflow credits

- Instrument Sans, Instrument Serif, Noto Sans Kannada: Google Fonts, SIL Open Font License 1.1. License texts alongside this notice.
- Tesseract.js 5.1.1 and tesseract.js-core 5.1.1: Apache-2.0; https://github.com/naptha/tesseract.js and https://github.com/naptha/tesseract.js-core. The local `vendor/` directory contains the official bundles and their accompanying notices.
- Latin-script OCR uses the Tesseract English trained data, Apache-2.0; the local file matches the `4.0.0` build in `@tesseract.js-data/eng@1.0.0`. This is a character-recognition resource, not a review classifier.
All fonts, OCR code, WebAssembly cores, and OCR language resources are served locally. OCR images stay in the browser. An explicit screening action sends text only to the existing local GESIS-980 API via the UI host.
