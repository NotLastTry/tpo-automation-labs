"""Позитивный UI-сценарий: отправка полностью заполненной формы."""

import re

from pages.contact_page import ContactFormData

VALID_DATA = ContactFormData()


def test_successful_submission(contact_page):
    """Все поля заполнены валидными данными — форма отправлена."""
    contact_page.open()

    contact_page.fill_form(VALID_DATA)
    contact_page.submit()

    assert contact_page.is_success_displayed(), (
        "После отправки валидной формы не появилось сообщение об успехе"
    )

    success_text = contact_page.get_success_text()
    assert "Спасибо" in success_text, f"Неожиданный текст успеха: {success_text!r}"

    number = contact_page.get_request_number()
    assert re.fullmatch(r"\d{5}", number), f"Номер обращения имеет неверный формат: {number!r}"

    assert not contact_page.is_form_displayed(), (
        "После успешной отправки форма должна быть скрыта"
    )
    assert contact_page.get_all_errors() == [], "В успешном сценарии ошибок быть не должно"
