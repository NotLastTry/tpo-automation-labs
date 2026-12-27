"""Общие фикстуры и настройки pytest.

Драйвер Chrome создаётся на каждый тест и закрывается после него. При падении
теста автоматически сохраняется скриншот в ``reports/screenshots``.
"""

from __future__ import annotations

import os
import shutil
import tempfile
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

PROJECT_ROOT = Path(__file__).resolve().parent
APP_URL = (PROJECT_ROOT / "app" / "index.html").as_uri()
TMP_DIR = PROJECT_ROOT / ".tmp"
REPORTS_DIR = PROJECT_ROOT / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Запустить Chrome с видимым окном (по умолчанию headless).",
    )


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_runtest_makereport(item: pytest.Item, call):
    """Сохранить результат каждой фазы теста в объекте item."""
    report = yield
    setattr(item, f"rep_{report.when}", report)
    return report


@pytest.fixture(scope="session")
def base_url() -> str:
    """URL тестируемой страницы (локальный файл app/index.html)."""
    return APP_URL


@pytest.fixture()
def driver(request: pytest.FixtureRequest):
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    # Chrome активно использует системный TEMP. В средах с ограниченным
    # доступом к нему браузер не стартует, поэтому направляем временные файлы
    # в папку проекта.
    os.environ["TEMP"] = str(TMP_DIR)
    os.environ["TMP"] = str(TMP_DIR)
    # Кэш драйверов Selenium Manager (по умолчанию ~/.cache/selenium).
    os.environ.setdefault("SE_CACHE_PATH", str(TMP_DIR / "selenium-cache"))

    profile_dir = Path(tempfile.mkdtemp(prefix="chrome-profile-", dir=TMP_DIR))

    options = Options()
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,1400")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"--user-data-dir={profile_dir}")
    options.add_argument(f"--crash-dumps-dir={TMP_DIR}")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    chrome = webdriver.Chrome(options=options)
    chrome.set_page_load_timeout(20)

    yield chrome

    failed = bool(getattr(request.node, "rep_call", None) and request.node.rep_call.failed)
    if failed:
        shot = SCREENSHOTS_DIR / f"{request.node.name}.png"
        try:
            chrome.save_screenshot(str(shot))
        except Exception:  # скриншот не должен скрывать исходную ошибку теста
            pass

    chrome.quit()
    shutil.rmtree(profile_dir, ignore_errors=True)


@pytest.fixture()
def contact_page(driver, base_url):
    """Готовая к работе страница контактной формы."""
    from pages.contact_page import ContactPage

    return ContactPage(driver, base_url)
