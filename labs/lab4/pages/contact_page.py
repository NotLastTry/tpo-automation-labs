"""Page Object контактной формы.

Класс ``ContactPage`` знает, где находятся поля формы и как с ними
взаимодействовать. Тесты работают только с методами этого класса и не
обращаются к локаторам напрямую — при изменении вёрстки правится одно место.
"""

from __future__ import annotations

from dataclasses import dataclass

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage, Locator


@dataclass(frozen=True)
class ContactFormData:
    """Набор данных для заполнения формы.

    Значения по умолчанию — валидный набор, который используется в
    позитивном тесте. Для негативных сценариев отдельные поля заменяются
    через ``dataclasses.replace``.
    """

    name: str = "Анна Смирнова"
    email: str = "anna.smirnova@example.ru"
    phone: str = "+7 (999) 123-45-67"
    topic: str = "order"
    message: str = "Здравствуйте! Хочу уточнить сроки доставки заказа № 12345."
    consent: bool = True


class ContactPage(BasePage):
    """Страница контактной формы."""

    # ------------------------------------------------------------------ #
    # Локаторы
    # ------------------------------------------------------------------ #
    FORM: Locator = (By.CSS_SELECTOR, "#contact-form")

    NAME_INPUT: Locator = (By.ID, "name")
    EMAIL_INPUT: Locator = (By.ID, "email")
    PHONE_INPUT: Locator = (By.ID, "phone")
    TOPIC_SELECT: Locator = (By.ID, "topic")
    MESSAGE_INPUT: Locator = (By.ID, "message")
    CONSENT_CHECKBOX: Locator = (By.ID, "consent")

    SUBMIT_BUTTON: Locator = (By.CSS_SELECTOR, "[data-testid='submit-button']")
    RESET_BUTTON: Locator = (By.CSS_SELECTOR, "[data-testid='reset-button']")

    SUCCESS_PANEL: Locator = (By.CSS_SELECTOR, "[data-testid='success-message']")
    REQUEST_NUMBER: Locator = (By.CSS_SELECTOR, "[data-testid='request-number']")
    NEW_REQUEST_BUTTON: Locator = (By.CSS_SELECTOR, "[data-testid='new-request-button']")

    ERROR_LOCATORS: dict[str, Locator] = {
        "name": (By.ID, "name-error"),
        "email": (By.ID, "email-error"),
        "phone": (By.ID, "phone-error"),
        "topic": (By.ID, "topic-error"),
        "message": (By.ID, "message-error"),
        "consent": (By.ID, "consent-error"),
    }

    FIELDS: tuple[str, ...] = ("name", "email", "phone", "topic", "message", "consent")

    # ------------------------------------------------------------------ #
    # Действия с отдельными полями
    # ------------------------------------------------------------------ #
    def fill_name(self, value: str) -> "ContactPage":
        self.type(self.NAME_INPUT, value)
        return self

    def fill_email(self, value: str) -> "ContactPage":
        self.type(self.EMAIL_INPUT, value)
        return self

    def fill_phone(self, value: str) -> "ContactPage":
        self.type(self.PHONE_INPUT, value)
        return self

    def fill_message(self, value: str) -> "ContactPage":
        self.type(self.MESSAGE_INPUT, value)
        return self

    def select_topic(self, value: str) -> "ContactPage":
        """Выбрать тему обращения по value опции: order / delivery / return / other."""
        Select(self.find(self.TOPIC_SELECT)).select_by_value(value)
        return self

    def set_consent(self, checked: bool = True) -> "ContactPage":
        checkbox = self.find(self.CONSENT_CHECKBOX)
        if checkbox.is_selected() != checked:
            checkbox.click()
        return self

    # ------------------------------------------------------------------ #
    # Сценарии
    # ------------------------------------------------------------------ #
    def fill_form(self, data: ContactFormData) -> "ContactPage":
        """Заполнить все поля формы переданными данными."""
        return (
            self.fill_name(data.name)
            .fill_email(data.email)
            .fill_phone(data.phone)
            .select_topic(data.topic)
            .fill_message(data.message)
            .set_consent(data.consent)
        )

    def submit(self) -> "ContactPage":
        self.click(self.SUBMIT_BUTTON)
        return self

    def submit_and_wait_success(self) -> "ContactPage":
        self.submit()
        self.wait.until(EC.visibility_of_element_located(self.SUCCESS_PANEL))
        return self

    # ------------------------------------------------------------------ #
    # Проверки состояния страницы
    # ------------------------------------------------------------------ #
    def is_form_displayed(self) -> bool:
        return self.is_visible(self.FORM, timeout=1)

    def is_success_displayed(self) -> bool:
        return self.is_visible(self.SUCCESS_PANEL, timeout=3)

    def get_success_text(self) -> str:
        if not self.is_success_displayed():
            return ""
        return self.get_text(self.SUCCESS_PANEL)

    def get_request_number(self) -> str:
        if not self.is_success_displayed():
            return ""
        return self.get_text(self.REQUEST_NUMBER)

    def get_error_text(self, field: str) -> str:
        """Текст ошибки под полем; пустая строка, если ошибки нет."""
        locator = self.ERROR_LOCATORS[field]
        if not self.is_visible(locator, timeout=1):
            return ""
        return self.get_text(locator)

    def get_all_errors(self) -> list[str]:
        """Список непустых сообщений об ошибках в порядке полей формы."""
        return [text for field in self.FIELDS if (text := self.get_error_text(field))]

    def is_field_invalid(self, field: str) -> bool:
        """Помечено ли поле как невалидное (класс обёртки field--invalid)."""
        wrapper = self.driver.find_element(By.CSS_SELECTOR, f'[data-field="{field}"]')
        classes = (wrapper.get_attribute("class") or "").split()
        return "field--invalid" in classes

    def clear_field(self, field: str) -> "ContactPage":
        """Очистить поле по его имени (используется в ручных проверках)."""
        locator = {
            "name": self.NAME_INPUT,
            "email": self.EMAIL_INPUT,
            "phone": self.PHONE_INPUT,
            "message": self.MESSAGE_INPUT,
        }[field]
        element = self.find(locator)
        element.clear()
        return self
