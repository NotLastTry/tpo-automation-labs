# Автотесты ТПО — лабораторные работы 3–6

[![Run tests](https://github.com/NotLastTry/tpo-automation-labs/actions/workflows/run-tests.yml/badge.svg)](https://github.com/NotLastTry/tpo-automation-labs/actions/workflows/run-tests.yml)

Учебный репозиторий для лабораторной работы № 9 по дисциплине
«Тестирование программного обеспечения». В репозиторий вынесены автотесты
из предыдущих работ:

| Каталог | Содержание | Инструменты |
|---|---|---|
| `labs/lab3` | UI-автотесты страницы входа | Python, Selenium, pytest |
| `labs/lab4` | Page Object и позитивные/негативные сценарии формы | Python, Selenium, pytest |
| `labs/lab5` | Проверки REST API JSONPlaceholder | requests, pytest, Postman/Newman |
| `labs/lab6` | Модульные тесты класса `Calculator` | pytest |

## Локальный запуск

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

cd labs\lab3; pytest -q; cd ..
cd lab4; pytest -q; cd ..
cd lab5; pytest -q; cd ..
cd lab6; pytest -q; cd ..
```

## CI/CD

Файл `.github/workflows/run-tests.yml` запускает все четыре набора тестов
на `ubuntu-latest` при каждом push в `main`, pull request и вручную через
`workflow_dispatch`. Chrome на runner'е уже установлен; Selenium Manager
автоматически подбирает совместимый ChromeDriver.
