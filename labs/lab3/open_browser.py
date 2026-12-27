"""Демонстрационный скрипт: открыть страницу входа и закрыть браузер."""

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

APP_URL = (Path(__file__).resolve().parent / "app" / "index.html").as_uri()

options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1440,1000")

driver = webdriver.Chrome(options=options)
try:
    driver.get(APP_URL)
    print("Title:", driver.title)
    print("URL:", driver.current_url)
finally:
    driver.quit()
