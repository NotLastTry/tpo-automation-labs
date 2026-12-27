# Лабораторная работа № 3

Первый UI-автотест на Python + Selenium WebDriver. Тестируемое приложение —
локальная страница входа «Учебный портал», написанная для лабораторной работы.

## Запуск

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

Проверяются три сценария: успешный вход, неверный пароль и выход из личного
кабинета. Chrome запускается в headless-режиме; драйвер подбирает Selenium
Manager, входящий в Selenium 4.
