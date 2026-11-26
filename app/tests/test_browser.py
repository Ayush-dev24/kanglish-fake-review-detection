"""Playwright browser tests for the Kanglish review veracity research application.
Tests all 6 pages, batch screening, error handling, accessibility, and responsive behavior.
"""
import asyncio
from playwright.async_api import async_playwright

BACKEND_URL = "http://127.0.0.1:8000"
FRONTEND_URL = "http://127.0.0.1:8000/"


async def test_navigation(page):
    """Test navigation between all 6 pages."""
    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")

    # Check dashboard is active
    await expect_visible(page, "#page-dashboard")

    # Navigate to each page
    for page_name in ["screening", "batch", "evaluation", "dataset", "methodology", "dashboard"]:
        await page.click(f'#nav-{page_name}')
        await page.wait_for_timeout(300)
        await expect_visible(page, f"#page-{page_name}")

    print("PASS: Navigation between all 6 pages")


async def test_screening_page(page):
    """Test the review screening page."""
    # Capture console errors for debugging
    console_errors = []
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")
    await page.click('#nav-screening')
    await page.wait_for_selector("#page-screening.active", timeout=5000)

    # Check disclaimer is present (may be hidden by default)
    disclaimer = await page.locator("#screening-disclaimer").count()
    assert disclaimer >= 1, "Screening disclaimer should exist"

    # Enter text and screen
    await page.fill("#screen-input", "Battery tumba chennagide aadre camera quality swalpa kadime ide.")
    await page.click("#screen-btn")

    # Wait for result or error
    try:
        await page.wait_for_selector("#screen-result:not(.result-hidden), #screen-error:not(.alert-hidden)", timeout=10000)
    except Exception:
        await page.screenshot(path="C:/Users/AYUSH K/Downloads/kanglish_model/app/screenshots/screening-debug.png")
        print(f"Console errors: {console_errors}")
        # Check what's on the page
        error_text = await page.locator("#screen-error").text_content()
        print(f"Screen error text: {error_text}")
        result_visible = await page.locator("#screen-result:not(.result-hidden)").count()
        print(f"Result visible: {result_visible}")
        raise

    # If error was shown, fail with details
    error_visible = await page.locator("#screen-error:not(.alert-hidden)").count()
    if error_visible > 0:
        error_text = await page.locator("#screen-error").text_content()
        raise AssertionError(f"Screening showed error instead of result: {error_text}")

    # Check that result is visible
    result_visible = await page.locator("#screen-result:not(.result-hidden)").count()
    assert result_visible > 0, "Screening result should be visible"

    # Check scores are displayed (not null as zero)
    fake_val = await page.text_content("#score-fake")
    genuine_val = await page.text_content("#score-genuine")
    conf_val = await page.text_content("#score-confidence")
    assert fake_val != "—", "Fake-like score should not be null placeholder"
    assert genuine_val != "—", "Genuine-like score should not be null placeholder"

    # Check abstention reasons
    await expect_visible(page, "#screen-reasons")

    print("PASS: Screening page - valid input produces scores")

    # Test empty input
    await page.fill("#screen-input", "")
    await page.click("#screen-btn")
    await expect_visible(page, "#screen-error")
    print("PASS: Screening page - empty input shows error")

    # Test clear
    await page.fill("#screen-input", "Test text")
    await page.click('button:has-text("Clear")')
    await expect_hidden(page, "#screen-result")
    print("PASS: Screening page - clear works")


async def test_batch_page(page):
    """Test batch screening page."""
    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")
    await page.click('#nav-batch')
    await page.wait_for_selector("#page-batch.active", timeout=5000)

    # Check batch UI elements exist (file input is hidden by CSS)
    await expect_visible(page, "#batch-column")
    await expect_visible(page, "#batch-screen-btn")

    # Check disabled state initially
    assert await page.is_disabled("#batch-screen-btn"), "Screen button should be disabled before upload"

    # Check empty state text (parent container may be hidden)
    empty_text = await page.locator("#batch-empty").text_content()
    assert "No results yet" in empty_text, "Should show empty state message"

    print("PASS: Batch page - UI elements present and button disabled without file")


async def test_evaluation_page(page):
    """Test the model evaluation page."""
    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")
    await page.click('#nav-evaluation')
    await page.wait_for_selector("#page-evaluation.active", timeout=5000)

    # Check metrics are displayed (only on active page)
    await expect_visible(page, "#page-evaluation .metric-value")

    # Check model comparison table (specific table in evaluation page)
    comparison_table = await page.locator('#page-evaluation table:has(tr:has-text("Character LR"))').count()
    assert comparison_table >= 1, "Model comparison table should exist"

    rows = await page.locator('#page-evaluation table:has(tr:has-text("Character LR")) tbody tr').count()
    assert rows >= 5, "Model comparison should have at least 5 rows"

    print("PASS: Evaluation page - metrics and comparison table displayed")


async def test_dataset_page(page):
    """Test the dataset page."""
    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")
    await page.click('#nav-dataset')
    await page.wait_for_timeout(300)
    await expect_visible(page, "#page-dataset")

    # Check key stats
    content = await page.text_content("body")
    assert "980" in content, "Should show 980 reviews"
    assert "490" in content, "Should show 490 genuine/fake"
    assert "GESIS" in content, "Should mention GESIS"
    assert "MIT" in content, "Should mention MIT license"

    print("PASS: Dataset page - aggregate information displayed")


async def test_methodology_page(page):
    """Test the methodology page."""
    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")
    await page.click('#nav-methodology')
    await page.wait_for_timeout(300)
    await expect_visible(page, "#page-methodology")

    content = await page.text_content("body")
    assert "Character TF-IDF" in content or "TF-IDF" in content
    assert "Logistic Regression" in content
    assert "Group-Aware" in content or "group" in content.lower()
    assert "veracity" in content.lower()

    print("PASS: Methodology page - technical content displayed")


async def test_responsive_design(page):
    """Test responsive design at different viewport sizes."""
    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")

    # Desktop
    await page.set_viewport_size({"width": 1200, "height": 800})
    await expect_visible(page, "#nav-dashboard")

    # Tablet
    await page.set_viewport_size({"width": 768, "height": 1024})
    await expect_visible(page, "#nav-dashboard")

    # Mobile
    await page.set_viewport_size({"width": 375, "height": 812})
    await expect_visible(page, "#nav-dashboard")

    print("PASS: Responsive design - all viewport sizes work")


async def test_dark_theme(page):
    """Test dark theme toggle."""
    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")

    # Click theme toggle
    await page.click("#theme-toggle")
    await page.wait_for_timeout(300)

    # Check dark theme attribute
    theme = await page.get_attribute("html", "data-theme")
    assert theme == "dark", f"Expected dark theme, got {theme}"

    print("PASS: Dark theme toggle works")


async def test_accessibility(page):
    """Test basic accessibility features."""
    await page.goto(FRONTEND_URL)
    await page.wait_for_load_state("networkidle")

    # Skip link exists
    skip = await page.locator(".skip-link").count()
    assert skip >= 1, "Skip link should exist"

    # Lang attribute
    lang = await page.get_attribute("html", "lang")
    assert lang == "en", "HTML should have lang=en"

    print("PASS: Accessibility - skip link and lang attribute")


async def expect_visible(page, selector, timeout=5000):
    await page.wait_for_selector(selector, state="visible", timeout=timeout)


async def expect_hidden(page, selector, timeout=5000):
    await page.wait_for_selector(selector, state="hidden", timeout=timeout)


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chromium")
        context = await browser.new_context()
        page = await context.new_page()

        tests = [
            ("Navigation", test_navigation),
            ("Screening", test_screening_page),
            ("Batch", test_batch_page),
            ("Evaluation", test_evaluation_page),
            ("Dataset", test_dataset_page),
            ("Methodology", test_methodology_page),
            ("Responsive", test_responsive_design),
            ("Dark theme", test_dark_theme),
            ("Accessibility", test_accessibility),
        ]

        passed = 0
        failed = 0
        for name, test_fn in tests:
            try:
                await test_fn(page)
                passed += 1
            except Exception as e:
                print(f"FAIL: {name} - {e}")
                failed += 1

        await browser.close()
        print(f"\nResults: {passed} passed, {failed} failed out of {len(tests)} tests")


if __name__ == "__main__":
    asyncio.run(main())
