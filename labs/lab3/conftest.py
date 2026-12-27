"""Фикстуры pytest для UI-автотестов страницы входа."""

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


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Запустить Chrome с видимым окном (по умолчанию headless).",
    )


@pytest.fixture(scope="session")
def base_url() -> str:
    return APP_URL


@pytest.fixture()
def driver(request: pytest.FixtureRequest):
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    os.environ["TEMP"] = str(TMP_DIR)
    os.environ["TMP"] = str(TMP_DIR)
    os.environ.setdefault("SE_CACHE_PATH", str(TMP_DIR / "selenium-cache"))

    profile_dir = Path(tempfile.mkdtemp(prefix="chrome-profile-", dir=TMP_DIR))
    options = Options()
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"--user-data-dir={profile_dir}")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    chrome = webdriver.Chrome(options=options)
    chrome.set_page_load_timeout(20)
    yield chrome
    chrome.quit()
    shutil.rmtree(profile_dir, ignore_errors=True)
