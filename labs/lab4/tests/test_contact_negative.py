"""Негативный UI-сценарий: обязательное поле не заполнено."""

from dataclasses import replace

from pages.contact_page import ContactFormData

VALID_DATA = ContactFormData()


def test_submit_with_empty_required_name(contact_page):
    """Пустое обязательное поле «Имя» — отправки нет, показана ошибка."""
    contact_page.open()

    contact_page.fill_form(replace(VALID_DATA, name=""))
    contact_page.submit()

    assert contact_page.get_error_text("name") == "Укажите имя", (
        "Под полем «Имя» ожидалось сообщение «Укажите имя»"
    )
    assert contact_page.is_field_invalid("name"), "Поле «Имя» не подсвечено как ошибочное"

    assert not contact_page.is_success_displayed(), (
        "Форма не должна отправляться, пока обязательное поле пустое"
    )
    assert contact_page.get_all_errors() == ["Укажите имя"], (
        "Остальные поля заполнены валидно, поэтому других ошибок быть не должно"
    )
