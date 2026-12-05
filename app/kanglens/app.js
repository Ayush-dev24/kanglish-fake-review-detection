(function () {
  "use strict";

  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => Array.from(root.querySelectorAll(selector));
  const VERSION = "gesis980-charlr-1.0.0";
  const TARGET = "source_review_veracity";
  const STATUS = "Insufficient evidence";
  const MAX_TEXT = 8000;
  const MAX_REVIEWS = 32;
  const MAX_JSON_BYTES = 262144;
  const MAX_CSV_BYTES = 1024 * 1024;
  const MISSING = "Not provided";
  const encoder = new TextEncoder();
  const directions = new Map([["fake_like", "Fake-like"], ["genuine_like", "Genuine-like"]]);
  const probability = value => Number.isFinite(value) && value >= 0 && value <= 1;
  const hasFields = (value, fields) => Boolean(value) && typeof value === "object" && !Array.isArray(value)
    && Object.keys(value).length === fields.length && fields.every(key => Object.hasOwn(value, key));
  const percent = value => value === null ? MISSING : `${(value * 100).toFixed(1)}%`;
  const direction = value => directions.get(value) ?? MISSING;

  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  function message(node, text = "") {
    node.textContent = text;
    node.hidden = !text;
  }

  class RequestError extends Error {}
  class ArchivedPreview extends RequestError {
    constructor() { super("Archived preview: live screening is disabled. No review text was sent."); }
  }

  async function request(path, { body, signal } = {}) {
    signal = signal ? AbortSignal.any([signal, AbortSignal.timeout(20000)]) : AbortSignal.timeout(20000);
    const response = await fetch(path, {
      mode: "same-origin", cache: "no-store", redirect: "error", referrerPolicy: "no-referrer", signal,
      ...(body === undefined ? {} : { method: "POST", headers: { "Content-Type": "application/json" }, body }),
    });
    if (response.status === 413) throw new RequestError("The request exceeds the 262,144-byte JSON limit.");
    if (response.status === 422) throw new RequestError("The backend rejected the text or request limits.");
    if (response.status === 503 && (path === "/health" || path === "/model-info")) {
      const state = await response.json().catch(() => null);
      if (hasFields(state, ["error"]) && state.error === "Backend forwarding is disabled in preview-only mode.") {
        throw new ArchivedPreview();
      }
    }
    if (!response.ok) throw new RequestError("The requested backend service is unavailable.");
    try {
      return await response.json();
    } catch (error) {
      if (signal.aborted) throw signal.reason;
      throw new RequestError("The backend did not return valid JSON.");
    }
  }

  function errorMessage(error) {
    if (error.name === "TimeoutError") return "The backend took too long to respond.";
    if (error instanceof RequestError) return error.message;
    return "The request could not be completed. No diagnostic score is shown.";
  }

  function verifiedModel(info) {
    return hasFields(info, ["model_version", "target", "operational_decisions_enabled", "threshold"])
      && info.model_version === VERSION && info.target === TARGET
      && info.operational_decisions_enabled === false && info.threshold === 0.8;
  }

  function verifiedHealth(health) {
    return hasFields(health, ["status", "model_version"]) && health.status === "ready" && health.model_version === VERSION;
  }

  function validResult(result) {
    return hasFields(result, ["model_version", "status", "diagnostic_direction", "fake_like", "genuine_like",
      "calibrated_confidence", "input_validation", "abstention_reasons"])
      && result.model_version === VERSION && result.status === "insufficient_evidence"
      && (result.diagnostic_direction === null || directions.has(result.diagnostic_direction))
      && hasFields(result.input_validation, ["eligible_for_diagnostic_score"])
      && typeof result.input_validation.eligible_for_diagnostic_score === "boolean"
      && (result.input_validation.eligible_for_diagnostic_score
        ? [result.fake_like, result.genuine_like, result.calibrated_confidence].every(probability)
        : [result.diagnostic_direction, result.fake_like, result.genuine_like, result.calibrated_confidence].every(value => value === null))
      && Array.isArray(result.abstention_reasons) && result.abstention_reasons.every(reason => typeof reason === "string");
  }

  function setConnection(state, text) {
    const dot = $("#connDot");
    if (dot) dot.className = `conn-dot ${state}`;
    for (const selector of ["#connText", "#connectionDetail", "#analyzeConnection"]) {
      const node = $(selector);
      if (node) node.textContent = text;
    }
  }

  async function checkConnection() {
    try {
      const health = await request("/health");
      if (!verifiedHealth(health)) {
        throw new RequestError("The protected research backend is not verified.");
      }
      const info = await request("/model-info");
      if (!verifiedModel(info)) throw new RequestError("The protected research backend is not verified.");
      setConnection("ok", "GESIS-980 is connected for research diagnostics only.");
    } catch (error) {
      const archived = error instanceof ArchivedPreview;
      setConnection("bad", archived ? "Offline preview. Live screening is off." : "Live screening is unavailable: the local API could not be verified.");
    }
  }

  async function postToVerifiedModel(path, payload, signal) {
    const body = JSON.stringify(payload);
    if (encoder.encode(body).byteLength > MAX_JSON_BYTES) {
      throw new RequestError("The reviews exceed the 262,144-byte JSON limit. Use a smaller batch.");
    }
    let info;
    try {
      if (!verifiedHealth(await request("/health", { signal }))) throw new RequestError("The frozen model is not ready.");
      info = await request("/model-info", { signal });
    } catch (error) {
      if (signal?.aborted || error instanceof ArchivedPreview) throw error;
      throw new RequestError("The protected research backend could not be verified. No review text was sent.");
    }
    if (!verifiedModel(info)) throw new RequestError("The protected research backend could not be verified. No review text was sent.");
    return request(path, { body, signal });
  }

  // Preserve Arena's views, keyboard focus, and local-only theme preference.
  const root = document.documentElement;
  const themeToggle = $("#themeToggle");
  const homeThemeToggle = $("#homeThemeToggle");
  const colorPreference = window.matchMedia("(prefers-color-scheme: dark)");
  let theme;
  try { theme = localStorage.getItem("kanglens-theme"); } catch { /* Storage may be disabled. */ }
  if (theme !== "light" && theme !== "dark") theme = null;
  function showTheme() {
    const dark = (theme ?? (colorPreference.matches ? "dark" : "light")) === "dark";
    root.dataset.theme = dark ? "dark" : "light";
    const label = dark ? "Light mode" : "Dark mode";
    $("#themeLabel").textContent = label;
    themeToggle.setAttribute("aria-label", `Switch to ${label.toLowerCase()}`);
    homeThemeToggle.setAttribute("aria-label", `Switch to ${label.toLowerCase()}`);
  }
  showTheme();
  colorPreference.addEventListener("change", showTheme);
  function toggleTheme() {
    theme = root.dataset.theme === "dark" ? "light" : "dark";
    try { localStorage.setItem("kanglens-theme", theme); } catch { /* The theme still applies. */ }
    showTheme();
  }
  themeToggle.addEventListener("click", toggleTheme);
  homeThemeToggle.addEventListener("click", toggleTheme);

  const views = new Map([["home", "Home"], ["analyze", "Analyze"], ["batch", "Batch"], ["dashboard", "Dashboard"],
    ["dataset", "Dataset"], ["experiments", "Experiments"]]);
  let connectionLoad;
  function refreshConnection() {
    connectionLoad ??= checkConnection().finally(() => { connectionLoad = null; });
  }

  function showView(name, focus = true) {
    if (!views.has(name)) return;
    const section = $(`#view-${name}`);
    if (!section) return;
    document.body.classList.toggle("home-active", name === "home");
    $("#workspaceView").textContent = views.get(name);
    $$(".nav-item[data-view]").forEach(button => {
      const active = button.dataset.view === name;
      button.classList.toggle("is-active", active);
      if (active) button.setAttribute("aria-current", "page");
      else button.removeAttribute("aria-current");
    });
    $$(".view").forEach(view => {
      view.hidden = view !== section;
      view.classList.toggle("is-active", view === section);
    });
    document.title = `KangLens / ${views.get(name)}`;
    if (focus) {
      const heading = $("h1", section);
      if (heading) {
        heading.tabIndex = -1;
        heading.focus({ preventScroll: true });
      }
      window.scrollTo({ top: 0, behavior: "instant" });
    }
    if (name !== "home") refreshConnection();
    if (name === "dashboard") void loadDashboardFacts();
    if (name === "experiments") void loadExperiments();
  }
  document.addEventListener("click", event => {
    const button = event.target.closest(".nav-item[data-view], [data-goto]");
    const view = button?.dataset.goto ?? button?.dataset.view;
    if (views.has(view)) {
      event.preventDefault();
      showView(view);
    }
  });

  const review = $("#reviewInput");
  const analyze = $("#analyzeBtn");
  const analyzeLabel = analyze.textContent;
  const resultPanel = $("#resultPanel");
  const resultEmpty = $("#resultEmpty");
  const analyzeError = $("#analyzeError");
  const normalizationDetails = $("#normalizationDetails");
  const normalizationContent = $("#normalizationContent");
  let activeReview;
  let reviewedText = null;
  let normalizationRequest;

  function textLength(text) {
    let length = 0;
    for (const _ of text) length++;
    return length;
  }

  function updateReview() {
    const length = textLength(review.value);
    $("#charCount").textContent = `${length} / ${MAX_TEXT}`;
    if (length > MAX_TEXT) review.setAttribute("aria-invalid", "true");
    else review.removeAttribute("aria-invalid");
    activeReview?.abort();
    normalizationRequest?.abort();
    normalizationRequest = null;
    reviewedText = null;
    normalizationDetails.open = false;
    normalizationDetails.hidden = true;
    normalizationContent.replaceChildren();
    resultPanel.hidden = true;
    resultEmpty.hidden = false;
    message(analyzeError);
  }

  function useReview(text) {
    review.value = text;
    updateReview();
    review.focus();
  }

  function renderResult(result, error) {
    const eligible = result?.input_validation.eligible_for_diagnostic_score;
    const confidence = result?.calibrated_confidence ?? null;
    const preview = error instanceof ArchivedPreview;
    const diagnostic = result?.diagnostic_direction;
    const fake = result?.fake_like ?? null;
    const genuine = result?.genuine_like ?? null;
    let scoreTitle = "Diagnostic scores available";
    if (fake !== null && genuine !== null) {
      scoreTitle = percent(fake) === percent(genuine) ? "Scores are tied at displayed precision"
        : `${fake > genuine ? "Fake-like" : "Genuine-like"} score is higher`;
    }
    const reasons = result?.abstention_reasons
      .filter(reason => !["independent_validation_pending", "below_development_threshold"].includes(reason))
      .map(reason => reason.replaceAll("_", " ")) ?? [];
    const title = $("#verdictText");
    title.classList.toggle("is-uncertain", !eligible);
    title.textContent = preview ? "Preview only" : !result ? "Screening unavailable"
      : !eligible ? "No diagnostic score" : diagnostic ? `${direction(diagnostic)} diagnostic` : scoreTitle;
    let explanation;
    if (preview) explanation = "Preview mode does not run GESIS-980. No review was scored.";
    else if (!result) explanation = "No verified screening result or diagnostic score is available.";
    else if (result.abstention_reasons.includes("below_development_threshold")) explanation = "These are model scores, not a classification. Confidence was below 80%, so the backend withheld a diagnostic direction.";
    else if (eligible) explanation = "GESIS-980 returned research diagnostics. Independent validation is pending, so there is no verdict.";
    else explanation = "This input did not pass the screening checks, so no diagnostic scores were returned.";
    $("#verdictSub").textContent = explanation + (reasons.length ? ` Screening notes: ${reasons.join(", ")}.` : "");
    $("#decisionStatus").hidden = !result;
    $("#directionTag").textContent = `Diagnostic direction: ${direction(diagnostic)}`;
    $("#fakeScore").textContent = percent(fake);
    $("#genuineScore").textContent = percent(genuine);
    $("#confValue").textContent = percent(confidence);
    $("#confBar").hidden = confidence === null;
    $("#confBar").setAttribute("aria-label", `Research diagnostic confidence: ${percent(confidence)}`);
    $("#confFill").classList.add("is-uncertain");
    $("#confFill").style.transform = `scaleX(${confidence ?? 0})`;
    normalizationDetails.hidden = !result;
    resultEmpty.hidden = true;
    resultPanel.hidden = false;
  }

  async function analyzeReview() {
    if (activeReview) return;
    const text = review.value;
    updateReview();
    if (!text.trim()) return message(analyzeError, "Enter review text first.");
    if (textLength(text) > MAX_TEXT) return message(analyzeError, "Reviews must contain at most 8,000 Unicode characters.");
    if (/[\uD800-\uDFFF]/u.test(text)) return message(analyzeError, "The review contains invalid Unicode text.");

    const controller = new AbortController();
    activeReview = controller;
    analyze.disabled = true;
    analyze.textContent = "Checking research backend...";
    analyze.setAttribute("aria-busy", "true");
    try {
      const result = await postToVerifiedModel("/screen", { text }, controller.signal);
      if (controller.signal.aborted) return;
      if (!validResult(result)) throw new RequestError("The backend returned an incompatible screening result.");
      reviewedText = text;
      renderResult(result);
    } catch (error) {
      if (!controller.signal.aborted) {
        renderResult(null, error);
        message(analyzeError, errorMessage(error));
        refreshConnection();
      }
    } finally {
      activeReview = null;
      analyze.disabled = false;
      analyze.textContent = analyzeLabel;
      analyze.removeAttribute("aria-busy");
    }
  }

  // HTML maxlength counts UTF-16 code units, not the API's Unicode code points.
  review.removeAttribute("maxlength");
  review.addEventListener("input", updateReview);
  review.addEventListener("keydown", event => {
    if (!event.isComposing && (event.ctrlKey || event.metaKey) && event.key === "Enter") {
      event.preventDefault();
      analyze.click();
    }
  });
  analyze.addEventListener("click", analyzeReview);
  $("#resetBtn").addEventListener("click", () => { clearOcr(); useReview(""); });
  for (const [label, text] of [
    ["Camera and battery", "Nanna phone camera daylight alli chennagide, aadre video madidaga battery swalpa bega kammi agutte."],
    ["Slow phone", "Idu phone calls ge olleyadu, aadre apps open madidaga swalpa slow aagide matte screen freeze agutte."],
    ["Display outdoors", "Display maneli tumba clear ide, aadre bisilalli brightness full madidru text odakke kashta agutte."],
    ["Charging and audio", "Charging tumba fast aagutte, aadre speaker volume jasthi madidaga sound swalpa crack aagutte."],
  ]) {
    const button = element("button", label, "sample-item");
    button.type = "button";
    button.addEventListener("click", () => useReview(text));
    $("#sampleList").append(button);
  }
  updateReview();

  function tableRow(values, { rowHeader = false, reviewColumn = false } = {}) {
    const row = element("tr");
    values.forEach((value, index) => {
      const isHeader = index === 0 && rowHeader;
      const cell = element(isHeader ? "th" : "td", value, index === 1 && reviewColumn ? "review-cell" : undefined);
      if (isHeader) cell.scope = "row";
      row.append(cell);
    });
    return row;
  }

  function validNormalization(data, text) {
    return hasFields(data, ["model_version", "input_text", "normalized_text", "total_tokens", "changed_tokens", "tokens"])
      && data.model_version === VERSION && data.input_text === text && typeof data.normalized_text === "string"
      && Array.isArray(data.tokens) && data.total_tokens === data.tokens.length
      && data.tokens.every(token => hasFields(token, ["original", "normalized", "tag", "reason", "changed"])
        && typeof token.original === "string" && (token.normalized === null || typeof token.normalized === "string")
        && typeof token.tag === "string" && typeof token.reason === "string" && typeof token.changed === "boolean")
      && data.changed_tokens === data.tokens.filter(token => token.changed).length;
  }

  function renderNormalization(data) {
    const tablist = element("div", undefined, "experiment-tabs");
    tablist.setAttribute("role", "tablist");
    tablist.setAttribute("aria-label", "Normalization comparison");
    const table = element("table", undefined, "data-table");
    const header = table.createTHead().insertRow();
    for (const label of ["Original", "Normalized", "Tag", "Reason", "Changed"]) {
      const cell = element("th", label);
      cell.scope = "col";
      header.append(cell);
    }
    const body = table.createTBody();
    for (const token of data.tokens) {
      body.append(tableRow([token.original, token.normalized ?? MISSING, token.tag, token.reason, token.changed ? "Yes" : "No"]));
    }
    const wrap = element("div", undefined, "table-wrap");
    wrap.append(table);
    const tabs = [];
    const panels = [];
    const contents = [["Original", element("pre", data.input_text)], ["Normalized", element("pre", data.normalized_text)],
      ["Tokens", data.tokens.length ? wrap : element("p", "No tokens returned.")]];
    function select(index, focus = false) {
      tabs.forEach((tab, i) => {
        tab.tabIndex = i === index ? 0 : -1;
        tab.setAttribute("aria-selected", String(i === index));
        panels[i].hidden = i !== index;
      });
      if (focus) tabs[index].focus();
    }
    contents.forEach(([label, content], i) => {
      const tab = element("button", label);
      const panel = element("div");
      tab.type = "button";
      tab.id = `normalization-tab-${i}`;
      panel.id = `normalization-panel-${i}`;
      panel.tabIndex = 0;
      tab.setAttribute("role", "tab");
      tab.setAttribute("aria-controls", panel.id);
      panel.setAttribute("role", "tabpanel");
      panel.setAttribute("aria-labelledby", tab.id);
      panel.append(content);
      tab.addEventListener("click", () => select(i));
      tab.addEventListener("keydown", event => {
        const next = { ArrowLeft: (i + tabs.length - 1) % tabs.length, ArrowRight: (i + 1) % tabs.length,
          Home: 0, End: tabs.length - 1 }[event.key];
        if (next !== undefined) {
          event.preventDefault();
          select(next, true);
        }
      });
      tabs.push(tab);
      panels.push(panel);
      tablist.append(tab);
    });
    select(0);
    const note = element("p", `Tokens changed: ${data.changed_tokens} of ${data.total_tokens}. This comparison is separate from the screening result.`);
    note.setAttribute("role", "status");
    normalizationContent.replaceChildren(note, tablist, ...panels);
  }

  normalizationDetails.addEventListener("toggle", async () => {
    if (!normalizationDetails.open || reviewedText === null || normalizationRequest) return;
    const text = reviewedText;
    const controller = new AbortController();
    normalizationRequest = controller;
    const status = element("p", "Loading optional normalization comparison...");
    status.setAttribute("role", "status");
    normalizationContent.replaceChildren(status);
    try {
      const data = await postToVerifiedModel("/normalization-diagnostic", { text }, controller.signal);
      if (controller.signal.aborted) return;
      if (!validNormalization(data, text)) throw new RequestError("Incompatible normalization response.");
      renderNormalization(data);
    } catch {
      if (!controller.signal.aborted) {
        normalizationRequest = null;
        status.textContent = "Normalization comparison is unavailable. The screening result is unchanged.";
      }
    }
  });

  const ocr = $("#ocrBtn");
  const ocrFile = $("#ocrFile");
  const ocrPanel = $("#ocrPanel");
  const ocrText = $("#ocrText");
  const ocrStatus = $("#ocrStatus");
  const ocrPreview = $("#ocrPreview");
  const ocrUse = $("#ocrUseBtn");
  let ocrWorker, previewUrl, ocrRun = 0;

  function clearOcr() {
    ocrRun++;
    if (ocrWorker) {
      void ocrWorker.terminate().catch(() => {});
      ocrWorker = null;
    }
    ocrPreview.removeAttribute("src");
    ocrPreview.hidden = true;
    if (previewUrl) URL.revokeObjectURL(previewUrl);
    previewUrl = null;
    ocrText.value = "";
    ocrUse.disabled = true;
    ocrStatus.textContent = "";
    ocrPanel.hidden = true;
    ocrFile.value = "";
  }

  ocrFile.accept = "image/png,image/jpeg,image/webp,image/gif,image/bmp,image/tiff";
  ocr.addEventListener("click", () => ocrFile.click());
  ocrFile.addEventListener("change", async () => {
    const file = ocrFile.files[0];
    if (!file) return;
    clearOcr();
    const run = ocrRun;
    ocrPanel.hidden = false;
    ocrText.focus();
    if (!/^image\/(png|jpeg|webp|gif|bmp|tiff)$/.test(file.type) || file.size > 10 * 1024 * 1024) {
      ocrStatus.textContent = "Choose a PNG, JPEG, WebP, GIF, BMP, or TIFF image no larger than 10 MB.";
      return;
    }
    previewUrl = URL.createObjectURL(file);
    ocrPreview.src = previewUrl;
    ocrPreview.hidden = false;
    if (!window.Tesseract?.createWorker) {
      ocrStatus.textContent = "Local OCR is unavailable. Paste the review text manually.";
      return;
    }
    ocrStatus.textContent = "Loading local Latin-script OCR...";
    let worker;
    try {
      // The Latin OCR model only extracts text. The classifier still screens Romanized Kanglish.
      worker = await window.Tesseract.createWorker("eng", 1, {
        workerPath: "/static/vendor/worker.min.js",
        corePath: "/static/vendor/core/",
        langPath: "/static/vendor/lang/",
        workerBlobURL: false,
        cacheMethod: "none",
      });
      if (run !== ocrRun) {
        await worker.terminate();
        return;
      }
      ocrWorker = worker;
      ocrStatus.textContent = "Reading image in this browser...";
      const { data } = await worker.recognize(file);
      if (run !== ocrRun) return;
      if (!ocrText.value) ocrText.value = data.text.trim();
      ocrUse.disabled = !ocrText.value.trim();
      ocrStatus.textContent = ocrText.value.trim() ? "Check or edit the text, then choose Use this text."
        : "No text found. Try a clearer image or paste the text manually.";
    } catch {
      if (run === ocrRun) ocrStatus.textContent = "Local OCR failed. You can still paste the review text manually.";
    } finally {
      if (worker && worker === ocrWorker) {
        ocrWorker = null;
        void worker.terminate().catch(() => {});
      }
    }
  });
  ocrText.addEventListener("input", () => { ocrUse.disabled = !ocrText.value.trim(); });
  $("#ocrCancel").addEventListener("click", () => { clearOcr(); ocr.focus(); });
  ocrUse.addEventListener("click", () => {
    const text = ocrText.value;
    if (!text.trim()) return;
    if (textLength(text) > MAX_TEXT) {
      ocrStatus.textContent = "Edit the extracted text down to 8,000 Unicode characters before using it.";
      ocrText.focus();
      return;
    }
    clearOcr();
    useReview(text);
  });

  // The CSV itself stays in the browser. Only nonblank review strings enter the JSON API.
  function* csvRecords(source) {
    let fields = [], field = "", state = "plain";
    for (let i = 0; i < source.length; i++) {
      const c = source[i];
      if (state === "quoted") {
        if (c !== '"') field += c;
        else if (source[i + 1] === '"') { field += '"'; i++; }
        else state = "closed";
      } else if (c === "," || c === "\r" || c === "\n") {
        fields.push(field);
        field = "";
        state = "plain";
        if (c !== ",") {
          if (c === "\r" && source[i + 1] === "\n") i++;
          yield fields;
          fields = [];
        }
      } else if (c === '"' && state === "plain" && !field) {
        state = "quoted";
      } else if (state === "closed" || c === '"') {
        throw new RequestError("Invalid CSV quoting. Double any quote inside a quoted field.");
      } else {
        field += c;
      }
    }
    if (state === "quoted") throw new RequestError("The CSV contains an unclosed quoted field.");
    if (fields.length || field || state === "closed") yield [...fields, field];
  }

  function parseCsv(source) {
    const records = csvRecords(source);
    const headers = records.next().value?.map(name => name.trim().toLowerCase()) ?? [];
    const columns = headers.flatMap((name, index) => name === "text" || name === "review" ? [index] : []);
    if (columns.length !== 1) throw new RequestError("The CSV header needs exactly one text or review column.");
    const [column] = columns;
    const rows = [], reviews = [], indexes = [];
    for (const fields of records) {
      if (column >= fields.length && !(fields.length === 1 && !fields[0].trim())) {
        throw new RequestError(`CSV review ${rows.length + 1} is missing its text column.`);
      }
      const text = fields[column] ?? "";
      if (text.trim()) {
        if (reviews.length >= MAX_REVIEWS) throw new RequestError("A batch can contain at most 32 nonblank reviews.");
        if (textLength(text) > MAX_TEXT) throw new RequestError(`CSV review ${rows.length + 1} exceeds 8,000 Unicode characters.`);
        indexes.push(rows.length);
        reviews.push({ text });
      }
      rows.push(text);
    }
    if (!rows.length) throw new RequestError("The CSV has a header but no review rows.");
    return { rows, reviews, indexes, column: headers[column] };
  }

  function csvCell(value) {
    let text = String(value ?? "");
    if (text.trim() && /^(?:[\t\r\n]|[\s\u0000-\u001f\u007f]*[=+@-])/.test(text.normalize("NFKC"))) text = `'${text}`;
    return `"${text.replaceAll('"', '""')}"`;
  }

  const PAGE_SIZE = 15;
  const dropzone = $("#dropzone");
  const csvFile = $("#csvFile");
  const batchRun = $("#batchRun");
  const batchRemove = $("#batchClear");
  const batchError = $("#batchError");
  const batchResults = $("#batchResults");
  const batchEmpty = $("#batchEmpty");
  let batchScores = new Map(), batchPage = 0, batchJob, pendingBatch;

  function renderBatchPage() {
    const { rows: batchRows } = pendingBatch;
    const pages = Math.max(1, Math.ceil(batchRows.length / PAGE_SIZE));
    const start = batchPage * PAGE_SIZE;
    $("#batchTableBody").replaceChildren(...batchRows.slice(start, start + PAGE_SIZE).map((text, i) => {
      const index = start + i;
      const result = batchScores.get(index);
      const status = result ? STATUS : text.trim() ? "No verified result" : "Blank (not sent)";
      return tableRow([index + 1, text.trim() ? text : "Blank (not sent)", status,
        direction(result?.diagnostic_direction), percent(result?.calibrated_confidence ?? null)], { rowHeader: true, reviewColumn: true });
    }));
    $("#pageInfo").textContent = `Page ${batchPage + 1} of ${pages}`;
    $("#prevPage").disabled = batchPage === 0;
    $("#nextPage").disabled = batchPage >= pages - 1;
    $("#pagination").hidden = pages === 1;
  }

  function renderBatch() {
    const { rows, reviews, column } = pendingBatch;
    $("#batchCount").textContent = `${rows.length} rows | ${batchScores.size} verified responses | ${rows.length - reviews.length} blank (not sent) | ${column} column`;
    $("#exportBtn").disabled = batchScores.size === 0;
    batchRun.textContent = `Screen ${reviews.length} ${reviews.length === 1 ? "review" : "reviews"}`;
    batchRun.disabled = reviews.length === 0;
    renderBatchPage();
    batchEmpty.hidden = true;
    batchResults.hidden = false;
  }

  function clearBatch() {
    batchJob?.abort();
    batchJob = null;
    pendingBatch = null;
    batchScores = new Map();
    batchPage = 0;
    batchRun.disabled = true;
    batchRun.textContent = "Screen reviews";
    csvFile.value = "";
    $("#batchFileInfo").hidden = true;
    $("#batchProgress").hidden = true;
    dropzone.removeAttribute("aria-busy");
    batchResults.hidden = true;
    batchEmpty.hidden = false;
    $("#batchTableBody").replaceChildren();
    message(batchError);
  }

  async function processCsv(file) {
    clearBatch();
    if (!/\.csv$/i.test(file.name)) return message(batchError, "Choose a .csv file.");
    if (file.size > MAX_CSV_BYTES) return message(batchError, "Choose a CSV no larger than 1 MiB.");
    const controller = new AbortController();
    batchJob = controller;
    $("#batchFileName").textContent = file.name;
    $("#batchFileInfo").hidden = false;
    $("#batchProgress").hidden = false;
    $("#progressFill").style.transform = "scaleX(1)";
    $("#progressText").textContent = "Reading CSV locally...";
    dropzone.setAttribute("aria-busy", "true");
    try {
      const bytes = await file.arrayBuffer();
      if (controller.signal.aborted) return;
      let source;
      try { source = new TextDecoder("utf-8", { fatal: true }).decode(bytes); }
      catch { throw new RequestError("The CSV is not valid UTF-8."); }
      pendingBatch = parseCsv(source);
      renderBatch();
    } catch (error) {
      if (!controller.signal.aborted) message(batchError, errorMessage(error));
    } finally {
      if (batchJob === controller) {
        batchJob = null;
        dropzone.removeAttribute("aria-busy");
        $("#batchProgress").hidden = true;
      }
    }
  }

  batchRun.addEventListener("click", async () => {
    if (!pendingBatch?.reviews.length || batchJob) return;
    const { reviews, indexes } = pendingBatch;
    const controller = new AbortController();
    batchJob = controller;
    batchScores.clear();
    renderBatch();
    batchRun.disabled = true;
    message(batchError);
    $("#batchProgress").hidden = false;
    $("#progressText").textContent = "Checking backend for research screening...";
    dropzone.setAttribute("aria-busy", "true");
    try {
      const results = await postToVerifiedModel("/screen-batch", { reviews }, controller.signal);
      if (controller.signal.aborted) return;
      if (!Array.isArray(results) || results.length !== reviews.length || !results.every(validResult)) {
        throw new RequestError("The backend returned an incompatible batch result. No diagnostic scores are shown.");
      }
      results.forEach((result, i) => batchScores.set(indexes[i], result));
    } catch (error) {
      if (!controller.signal.aborted) message(batchError, errorMessage(error));
    } finally {
      if (batchJob === controller) {
        batchJob = null;
        dropzone.removeAttribute("aria-busy");
        $("#batchProgress").hidden = true;
        renderBatch();
      }
    }
  });

  dropzone.addEventListener("click", event => { if (event.target !== csvFile) csvFile.click(); });
  dropzone.addEventListener("keydown", event => {
    if (event.target === dropzone && (event.key === "Enter" || event.key === " ")) {
      event.preventDefault();
      csvFile.click();
    }
  });
  for (const type of ["dragenter", "dragover", "dragleave", "drop"]) dropzone.addEventListener(type, event => {
    event.preventDefault();
    dropzone.classList.toggle("is-drag", type === "dragenter" || type === "dragover");
    if (type === "drop" && event.dataTransfer.files.length) void processCsv(event.dataTransfer.files[0]);
  });
  csvFile.addEventListener("change", () => { if (csvFile.files.length) void processCsv(csvFile.files[0]); });
  batchRemove.addEventListener("click", () => { clearBatch(); dropzone.focus(); });
  $("#prevPage").addEventListener("click", () => { batchPage--; renderBatchPage(); });
  $("#nextPage").addEventListener("click", () => { batchPage++; renderBatchPage(); });
  $("#exportBtn").addEventListener("click", () => {
    if (!batchScores.size) return;
    const lines = ["index,status,diagnostic_direction,calibrated_confidence,fake_like,genuine_like"];
    pendingBatch.rows.forEach((text, i) => {
      const score = batchScores.get(i);
      const status = score ? STATUS : text.trim() ? "No verified result" : "Blank (not sent)";
      lines.push([i + 1, status, score?.diagnostic_direction, score?.calibrated_confidence,
        score?.fake_like, score?.genuine_like].map(csvCell).join(","));
    });
    const url = URL.createObjectURL(new Blob(["\uFEFF", lines.join("\r\n"), "\r\n"], { type: "text/csv;charset=utf-8" }));
    const link = element("a");
    link.href = url;
    link.download = "kanglens-research-results.csv";
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  });

  const metrics = [
    ["accuracy", "Accuracy", "Fraction of archived development predictions matching the source label."],
    ["macro_f1", "Macro F1", "F1 averaged equally across the two source-label classes."],
    ["roc_auc", "ROC AUC", "Ranking performance across classification thresholds."],
    ["pr_auc_ap", "Average precision (PR AUC)", "Summary of the precision-recall tradeoff."],
    ["brier", "Brier score", "Mean squared probability error; lower is better."],
    ["ece_10", "ECE (10 bins)", "Estimated calibration gap over ten bins; lower is better."],
    ["coverage", "Diagnostic coverage", "Fraction of archived cases meeting the numerical confidence threshold."],
    ["selective_accuracy", "Selective accuracy", "Label agreement only within that threshold-selected subset."],
  ];
  let metricsLoading = false;
  let metricsLoaded = false;
  let archiveLoad;

  function readArchive() {
    archiveLoad ??= request("/static/research-metrics.json").then(data => {
      if (!hasFields(data, ["population", "model_family", "n", ...metrics.map(([key]) => key)])
        || data.population !== "GESIS-980 grouped development OOF" || data.model_family !== "Phase 2 character LR"
        || data.n !== 980 || !metrics.every(([key]) => probability(data[key]))) {
        throw new RequestError("Incompatible research metrics.");
      }
      return data;
    }).catch(error => {
      archiveLoad = null;
      throw error;
    });
    return archiveLoad;
  }

  async function loadHomeFacts() {
    const note = $("#homeStatsNote");
    const retry = $("#homeStatsRetry");
    retry.hidden = true;
    note.textContent = "Loading the local results archive…";
    try {
      const data = await readArchive();
      $("#homeCorpus").textContent = data.n;
      $("#homeAccuracy").textContent = `${(data.accuracy * 100).toFixed(2)}%`;
      $("#homeF1").textContent = data.macro_f1.toFixed(4);
      $("#homeAuc").textContent = data.roc_auc.toFixed(4);
      note.textContent = "Development estimates only, not an independent test of naturally authored Kanglish.";
    } catch {
      note.textContent = "The local results archive is unavailable.";
      retry.hidden = false;
    }
  }

  async function loadDashboardFacts() {
    const note = $("#dashboardArchive");
    const summary = $("#dashboardMetrics");
    try {
      const data = await readArchive();
      $("#dashAccuracy").textContent = `${(data.accuracy * 100).toFixed(2)}%`;
      $("#dashF1").textContent = data.macro_f1.toFixed(4);
      $("#dashAuc").textContent = data.roc_auc.toFixed(4);
      note.textContent = `Saved out-of-fold scores for ${data.n} converted development reviews, not an independent test on natural Kanglish.`;
      summary.hidden = false;
    } catch {
      note.textContent = "The local results archive is unavailable. The frozen model card below is still available.";
      summary.hidden = true;
    }
  }

  async function loadExperiments() {
    if (metricsLoading || metricsLoaded) return;
    const loading = $("#expLoading");
    const content = $("#expBody");
    const table = $("#expBaselineTable");
    metricsLoading = true;
    content.hidden = true;
    message(loading, "Loading archived research metrics...");
    try {
      const data = await readArchive();
      const selected = Math.round(data.coverage * data.n);
      const correct = Math.round(data.selective_accuracy * selected);
      for (const [prefix, rate, numerator, denominator] of [
        ["overall", data.accuracy, Math.round(data.accuracy * data.n), data.n],
        ["coverage", data.coverage, selected, data.n],
        ["selected", data.selective_accuracy, correct, selected],
      ]) {
        $(`#${prefix}Value`).textContent = `${(rate * 100).toFixed(2)}%`;
        $(`#${prefix}Count`).textContent = `${numerator} / ${denominator}`;
        $(`#${prefix}Bar`).style.width = `${rate * 100}%`;
      }
      const rows = [["Population", data.population, "Grouped development estimates, not independent validation."],
        ["Model family", data.model_family, "Character TF-IDF and logistic regression."],
        ["Reviews", data.n, "Kanglish conversions of source-labeled smartphone reviews."],
        ...metrics.map(([key, label, description]) => [label,
          ["accuracy", "coverage", "selective_accuracy"].includes(key) ? `${(data[key] * 100).toFixed(2)}%` : data[key].toFixed(4), description])];
      (table.tBodies[0] ?? table.createTBody()).replaceChildren(...rows.map(values => tableRow(values, { rowHeader: true })));
      message(loading);
      content.hidden = false;
      metricsLoaded = true;
    } catch {
      message(loading, "Verified archived research metrics are unavailable. No substitute values are shown.");
    } finally {
      metricsLoading = false;
    }
  }

  const homeScenes = {
    input: ["01", "Input scope", "Kanglish smartphone reviews, written in Latin script.", "Not a Kannada-only or English-only screening tool."],
    method: ["02", "Frozen model", "Character TF-IDF and calibrated logistic regression.", "Spelling normalization is a separate comparison."],
    output: ["03", "Operational status", "Insufficient evidence", "Diagnostic scores can be withheld. This is not a fraud verdict."],
  };
  const sceneButtons = $$("[data-home-scene]");
  sceneButtons.forEach(button => button.addEventListener("click", () => {
    const [index, label, text, detail] = homeScenes[button.dataset.homeScene];
    $("#homeSceneIndex").textContent = `${index} / 03`;
    $("#homeSceneLabel").textContent = label;
    $("#homeSceneText").textContent = text;
    $("#homeSceneDetail").textContent = detail;
    sceneButtons.forEach(option => option.setAttribute("aria-pressed", String(option === button)));
  }));
  $("#homeStatsRetry").addEventListener("click", loadHomeFacts);
  showView("home", false);
  void loadHomeFacts();
}());
