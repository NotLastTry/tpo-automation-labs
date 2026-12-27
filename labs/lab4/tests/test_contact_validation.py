"""Дополнительные негативные проверки, покрывающие правила из матрицы решений.

Эти тесты не входят в обязательное задание, но показывают, что один и тот же
Page Object переиспользуется для разных наборов данных.
"""

from dataclasses import replace

import pytest

from pages.contact_page import ContactFormData

VALID_DATA = ContactFormData()

ERROR_EMAIL = "Введите корректный e-mail, например name@example.ru"
ERROR_PHONE = "Телефон в формате +7 (999) 123-45-67"
ERROR_MESSAGE_LENGTH = "Сообщение должно содержать от 10 до 500 символов"
ERROR_CONSENT = "Подтвердите согласие на обработку персональных данных"


@pytest.mark.parametrize(
    ("data", "field", "expected_error"),
    [
        pytest.param(
            replace(VALID_DATA, email="anna.smirnova@example"),
            "email",
            ERROR_EMAIL,
            id="invalid-email-format",
        ),
        pytest.param(
            replace(VALID_DATA, phone="+7 999 123-45-67"),
            "phone",
            ERROR_PHONE,
            id="invalid-phone-format",
        ),
        pytest.param(
            replace(VALID_DATA, message="Коротко"),
            "message",
            ERROR_MESSAGE_LENGTH,
            id="message-too-short",
        ),
        pytest.param(
            replace(VALID_DATA, message="а" * 501),
            "message",
            ERROR_MESSAGE_LENGTH,
            id="message-too-long",
        ),
        pytest.param(
            replace(VALID_DATA, consent=False),
            "consent",
            ERROR_CONSENT,
            id="consent-not-given",
        ),
        pytest.param(
            replace(VALID_DATA, name="   "),
            "name",
            "Укажите имя",
            id="name-only-spaces",
        ),
    ],
)
def test_invalid_field_blocks_submission(contact_page, data, field, expected_error):
    """Невалидное значение поля блокирует отправку и показывает точный текст ошибки."""
    contact_page.open()

    contact_page.fill_form(data)
    contact_page.submit()

    assert contact_page.get_error_text(field) == expected_error
    assert contact_page.is_field_invalid(field)
    assert not contact_page.is_success_displayed(), "Форма отправилась, несмотря на ошибку валидации"
    assert contact_page.get_all_errors() == [expected_error], (
        "Остальные поля валидны, поэтому ожидается ровно одна ошибка"
    )
