import os
import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")


@pytest.fixture
def driver():
    options = ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    # CI/headless mode
    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    service = ChromeService(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.implicitly_wait(5)
    yield browser
    browser.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            filename = f"{item.name}_{int(time.time())}.png"
            path = os.path.join(SCREENSHOT_DIR, filename)
            driver.save_screenshot(path)
            print(f"\nScreenshot saved: {path}")

            # Attach screenshot to pytest-html report if available
            if hasattr(report, "extras"):
                import base64

                with open(path, "rb") as f:
                    encoded = base64.b64encode(f.read()).decode("utf-8")
                report.extras.append(
                    pytest.html.extras.image(encoded, mime_type="image/png")
                )
