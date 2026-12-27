"""Базовый класс Page Object.

Содержит общие для всех страниц операции: открытие страницы, поиск и ожидание
элементов, ввод текста, клики, чтение текста и снимки экрана. Конкретные
страницы наследуются от ``BasePage`` и описывают только свои локаторы и
действия пользователя.
"""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Локатор Selenium: пара (стратегия поиска, значение), например (By.ID, "name").
Locator = Tuple[str, str]


class BasePage:
    """Общие действия над страницей, не зависящие от её содержимого."""

    def __init__(self, driver: WebDriver, url: str = "", timeout: float = 10) -> None:
        self.driver = driver
        self.url = url
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    # ------------------------------------------------------------------ #
    # Навигация
    # ------------------------------------------------------------------ #
    def open(self) -> "BasePage":
        """Открыть страницу по URL, переданному в конструкторе."""
        if not self.url:
            raise ValueError("URL страницы не задан")
        self.driver.get(self.url)
        return self

    @property
    def title(self) -> str:
        return self.driver.title

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    # ------------------------------------------------------------------ #
    # Ожидания и поиск элементов
    # ------------------------------------------------------------------ #
    def find(self, locator: Locator) -> WebElement:
        """Дождаться, пока элемент станет видимым, и вернуть его."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_present(self, locator: Locator) -> WebElement:
        """Дождаться появления элемента в DOM (не обязательно видимого)."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_clickable(self, locator: Locator) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_all(self, locator: Locator) -> list[WebElement]:
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def is_visible(self, locator: Locator, timeout: float | None = None) -> bool:
        """Проверить видимость элемента, не выбрасывая исключение при неудаче."""
        wait_time = self.timeout if timeout is None else timeout
        try:
            WebDriverWait(self.driver, wait_time, poll_frequency=0.2).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_present(self, locator: Locator) -> bool:
        return bool(self.driver.find_elements(*locator))

    # ------------------------------------------------------------------ #
    # Действия
    # ------------------------------------------------------------------ #
    def click(self, locator: Locator) -> "BasePage":
        self.find_clickable(locator).click()
        return self

    def type(self, locator: Locator, text: str) -> "BasePage":
        """Очистить поле и ввести текст."""
        element = self.find(locator)
        element.clear()
        if text:
            element.send_keys(text)
        return self

    def get_text(self, locator: Locator) -> str:
        return self.find(locator).text.strip()

    def get_attribute(self, locator: Locator, name: str) -> str | None:
        return self.find(locator).get_attribute(name)

    def take_screenshot(self, path: str | Path) -> Path:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.driver.save_screenshot(str(path))
        return path
