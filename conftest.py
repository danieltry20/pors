import os
import re
import time
import base64
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

load_dotenv()


def pytest_addoption(parser):
    parser.addoption(
        "--ss-pass",
        action="store_true",
        default=False,
        help="Ambil screenshot juga saat test PASS",
    )


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL")


@pytest.fixture(scope="session")
def credentials():
    return {
        "username": os.getenv("TEST_USERNAME", ""),
        "password": os.getenv("TEST_PASSWORD", ""),
    }


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()


def _safe_filename(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9_\-\.]+", "_", s)
    return s.strip("_")


def _save_screenshot(driver, item, report, status_dir: str):
    root = Path(str(item.config.rootpath))
    screenshots_dir = root / "screenshots" / status_dir
    reports_dir = root / "reports"
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(exist_ok=True)

    ts = time.strftime("%Y%m%d-%H%M%S")
    filename = f"{_safe_filename(report.nodeid)}_{ts}.png"
    path = screenshots_dir / filename

    driver.save_screenshot(str(path))
    print(f"\n[SCREENSHOT] {status_dir}: {path}")

    try:
        import pytest_html

        extra = getattr(report, "extra", [])
        b64 = base64.b64encode(path.read_bytes()).decode("utf-8")
        html = (
            f"<div>"
            f"<p><b>Screenshot ({status_dir}):</b> {path.name}</p>"
            f'<img src="data:image/png;base64,{b64}" style="max-width: 900px; border:1px solid #ddd;" />'
            f"</div>"
        )
        extra.append(pytest_html.extras.html(html))
        report.extra = extra
    except Exception:
        pass


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    drv = item.funcargs.get("driver")
    if not drv:
        return

    # screenshot saat FAIL
    if report.failed:
        try:
            _save_screenshot(drv, item, report, "failed")
        except Exception as e:
            print(f"\n[SCREENSHOT] failed to save (failed): {e}")
        return

    if report.passed and item.config.getoption("--ss-pass"):
        try:
            _save_screenshot(drv, item, report, "passed")
        except Exception as e:
            print(f"\n[SCREENSHOT] failed to save (passed): {e}")
