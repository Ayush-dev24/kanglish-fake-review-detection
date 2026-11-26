"""Capture application screenshots for all 6 pages."""
import os
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

FRONTEND_URL = os.environ.get("APP_URL","http://127.0.0.1:8000/")
SCREENSHOT_DIR = Path(__file__).resolve().parents[1] / "screenshots"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

PAGES = [
    ("dashboard", "01-dashboard.png"),
    ("screening", "02-screening.png"),
    ("batch", "03-batch.png"),
    ("evaluation", "04-evaluation.png"),
    ("dataset", "05-dataset.png"),
    ("methodology", "06-methodology.png"),
]


async def capture_screenshots():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="chromium")
        context = await browser.new_context(viewport={"width": 1200, "height": 800})
        page = await context.new_page()

        await page.goto(FRONTEND_URL)
        await page.wait_for_load_state("networkidle")

        for page_name, filename in PAGES:
            await page.click(f"#nav-{page_name}")
            await page.wait_for_selector(f"#page-{page_name}.active", timeout=5000)
            await page.wait_for_timeout(500)
            await page.screenshot(path=str(SCREENSHOT_DIR / filename), full_page=True)
            print(f"Captured: {filename}")

        # Screening with result - navigate to screening page first
        await page.click("#nav-screening")
        await page.wait_for_selector("#page-screening.active", timeout=5000)
        await page.fill("#screen-input", "Battery tumba chennagide aadre camera quality swalpa kadime ide.")
        await page.click("#screen-btn")
        await page.wait_for_selector("#screen-result:not(.result-hidden)", timeout=15000)
        await page.screenshot(path=str(SCREENSHOT_DIR / "07-screening-result.png"), full_page=True)
        print("Captured: 07-screening-result.png")

        # Dark theme
        await page.click("#theme-toggle")
        await page.wait_for_timeout(300)
        await page.screenshot(path=str(SCREENSHOT_DIR / "08-dark-theme.png"), full_page=True)
        print("Captured: 08-dark-theme.png")

        await browser.close()
        print(f"\nAll screenshots saved to {SCREENSHOT_DIR}")


if __name__ == "__main__":
    asyncio.run(capture_screenshots())
