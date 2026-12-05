"""Verify the running local KangLens app with Chromium and synthetic inputs."""

import argparse
import csv
import re
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

SAMPLE = "Ee phone battery tumba chennagide aadre camera quality swalpa kadime ide."
SCREENSHOTS = Path(__file__).resolve().parents[1] / "screenshots" / "kanglens"
VIEWS = ("home", "analyze", "batch", "dashboard", "dataset", "experiments")


def show(page, view):
    if page.locator(f"#view-{view}").is_visible():
        return
    if page.locator("#view-home").is_visible():
        page.locator(".home-hero-actions [data-goto=analyze]").click()
    if view != "analyze" or not page.locator("#view-analyze").is_visible():
        page.locator(f".nav-item[data-view={view}]").click()
    expect(page.locator(f"#view-{view} h1")).to_be_visible()


def screen(page, text):
    show(page, "analyze")
    page.locator("#reviewInput").fill(text)
    with page.expect_response(lambda response: urlsplit(response.url).path == "/screen") as result:
        page.get_by_role("button", name="Analyze review").click()
    response = result.value
    assert response.ok and response.request.post_data_json == {"text": text}
    expect(page.locator("#resultPanel")).to_be_visible()
    expect(page.locator("#decisionStatus")).to_contain_text("Insufficient evidence")
    return response.json()


def verify(page, url):
    requests = []
    page.context.on("request", lambda request: requests.append(request))
    page.goto(url)
    expect(page.locator("#homeF1")).to_have_text(re.compile(r"^0\.\d+$"))
    assert not any(request.method == "POST" for request in requests)
    for view in VIEWS:
        show(page, view)
    expect(page.locator("#expBody")).to_be_visible()

    result = screen(page, SAMPLE)
    assert abs(result["fake_like"] + result["genuine_like"] - 1) < 1e-9
    def wrong_model(route):
        route.fulfill(json={"model_version": "gesis980-charlr-1.0.0", "target": "source_review_veracity",
                            "operational_decisions_enabled": False, "threshold": 0.5})

    page.route("**/model-info", wrong_model)
    page.locator("#normalizationDetails summary").click()
    expect(page.locator("#normalizationContent")).to_contain_text("Normalization comparison is unavailable", timeout=5000)
    assert not any(urlsplit(request.url).path == "/normalization-diagnostic" for request in requests)
    page.unroute("**/model-info", wrong_model)
    page.locator("#normalizationDetails summary").click()
    with page.expect_response(lambda response: urlsplit(response.url).path == "/normalization-diagnostic") as diagnostic:
        page.locator("#normalizationDetails summary").click()
    response = diagnostic.value
    assert response.ok and response.request.method == "POST" and not urlsplit(response.url).query
    assert response.request.post_data_json == {"text": SAMPLE}
    expect(page.locator("#normalizationContent")).to_contain_text("Tokens changed:")

    result = screen(page, "phone")
    assert result["fake_like"] is None and "short_input" in result["abstention_reasons"]
    page.locator("#reviewInput").fill("edited")
    expect(page.locator("#resultPanel")).to_be_hidden()

    image = page.context.new_page()
    image.set_content('<p style="font: bold 56px Arial; color: black; background: white; padding: 25px">PHONE CAMERA TEST</p>')
    png = image.locator("p").screenshot()
    image.close()
    posts = sum(request.method == "POST" for request in requests)
    page.locator("#ocrFile").set_input_files({"name": "synthetic.png", "mimeType": "image/png", "buffer": png})
    expect(page.locator("#ocrText")).to_have_value(re.compile(r"PHONE\s+CAMERA", re.I), timeout=30000)
    page.get_by_role("button", name="Use this text").click()
    expect(page.locator("#reviewInput")).to_have_value(re.compile(r"PHONE\s+CAMERA", re.I))
    assert sum(request.method == "POST" for request in requests) == posts, "OCR sent a screening request"
    page.locator("#ocrFile").set_input_files({"name": "synthetic.png", "mimeType": "image/png", "buffer": png})
    expect(page.locator("#ocrPanel")).to_be_visible()
    page.get_by_role("button", name="Reset", exact=True).click()
    expect(page.locator("#ocrPanel")).to_be_hidden()

    show(page, "batch")
    multiline = SAMPLE + "\nStill testing the camera."
    source = f'id,text\r\n1,"{multiline}"\r\n2,""\r\n3,"phone"\r\n'.encode("utf-8")
    page.locator("#csvFile").set_input_files({"name": "synthetic.csv", "mimeType": "text/csv", "buffer": source})
    run_batch = page.get_by_role("button", name="Screen 2 reviews")
    expect(run_batch).to_be_enabled(timeout=5000)
    expect(page.locator("#batchCount")).to_contain_text("3 rows | 0 verified responses | 1 blank")
    assert not any(urlsplit(request.url).path == "/screen-batch" for request in requests)
    page.route("**/model-info", wrong_model)
    run_batch.click()
    expect(page.locator("#batchError")).to_contain_text("No review text was sent")
    expect(page.locator("#batchTableBody tr").first).to_contain_text("No verified result")
    expect(page.get_by_role("button", name="Export CSV")).to_be_disabled()
    assert not any(urlsplit(request.url).path == "/screen-batch" for request in requests)
    page.unroute("**/model-info", wrong_model)
    with page.expect_response(lambda response: urlsplit(response.url).path == "/screen-batch") as batch:
        run_batch.click()
    response = batch.value
    assert response.ok and response.request.post_data_json == {"reviews": [{"text": multiline}, {"text": "phone"}]}
    expect(page.locator("#batchCount")).to_contain_text("3 rows | 2 verified responses | 1 blank")
    expect(page.locator("#batchTableBody tr").nth(1)).to_contain_text("Blank (not sent)")
    with page.expect_download() as export:
        page.get_by_role("button", name="Export CSV").click()
    rows = list(csv.DictReader(export.value.path().read_text(encoding="utf-8-sig").splitlines()))
    assert [row["index"] for row in rows] == ["1", "2", "3"] and all("text" not in row for row in rows)
    assert rows[1]["status"] == "Blank (not sent)"
    page.locator("#csvFile").set_input_files({"name": "ambiguous.csv", "mimeType": "text/csv",
                                             "buffer": b"text,review\none,two\n"})
    expect(page.locator("#batchError")).to_contain_text("exactly one")

    page.locator("#themeToggle").press("Enter")
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    page.reload()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    for width in (390, 768):
        page.set_viewport_size({"width": width, "height": 844})
        for view in VIEWS:
            show(page, view)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (view, width)
    origin = urlsplit(url)
    assert not any((target.scheme, target.netloc) != (origin.scheme, origin.netloc)
                   for target in (urlsplit(request.url) for request in requests)
                   if target.scheme not in ("about", "blob", "data"))


def capture(page, url):
    page.goto(url)
    expect(page.locator("#homeF1")).to_have_text(re.compile(r"^0\.\d+$"))
    SCREENSHOTS.mkdir()
    for name, view, ready in (
        ("01-dashboard", "dashboard", "#dashboardMetrics"),
        ("02-screening", "analyze", "#resultEmpty"),
        ("03-batch", "batch", "#batchEmpty"),
        ("04-evaluation", "experiments", "#expBody"),
        ("05-dataset", "dataset", "#datasetBody"),
        ("06-methodology", "home", "#homeHowTitle"),
    ):
        show(page, view)
        expect(page.locator(ready)).to_be_visible()
        if view == "home":
            page.locator("[data-home-scene=method]").click()
        else:
            expect(page.locator("#connText")).to_contain_text("is connected")
        page.screenshot(path=SCREENSHOTS / f"{name}.png", full_page=True, animations="disabled")
    screen(page, SAMPLE)
    page.screenshot(path=SCREENSHOTS / "07-screening-result.png", full_page=True, animations="disabled")
    page.locator("#themeToggle").click()
    expect(page.locator("html")).to_have_attribute("data-theme", "dark")
    expect(page.locator("#resultPanel")).to_be_visible()
    page.screenshot(path=SCREENSHOTS / "08-dark-theme.png", full_page=True, animations="disabled")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--capture", action="store_true", help="Capture the eight README states into a new directory")
    args = parser.parse_args()
    url = f"http://127.0.0.1:{args.port}/"
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context(viewport={"width": 1200, "height": 800}, color_scheme="light")
        context.set_default_timeout(12000)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda entry: errors.append(entry.text) if entry.type == "error" else None)
        if args.capture:
            capture(page, url)
        else:
            verify(page, url)
        assert not errors, "Browser console errors: " + " | ".join(errors)
        browser.close()
    print("Captured 8 README screenshots." if args.capture else "KangLens Chromium workflow passed.")


if __name__ == "__main__":
    main()
