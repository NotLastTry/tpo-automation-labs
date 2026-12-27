# Лабораторная работа № 5

Тестирование REST API JSONPlaceholder в Postman и Python.

## Состав

- `postman/TPO_LR5.postman_collection.json` — коллекция из трёх запросов
  (GET, POST, PUT) со скриптами проверок на JavaScript;
- `postman/TPO_LR5.postman_environment.json` — окружение с `baseUrl`;
- `tests/test_api.py` — те же проверки на Python (`requests` + `pytest`);
- `reports/newman-run.json` — машинный отчёт прогона коллекции.

## Запуск

```powershell
pip install -r requirements.txt
pytest -q
newman run postman/TPO_LR5.postman_collection.json `
  -e postman/TPO_LR5.postman_environment.json `
  --reporters cli,json --reporter-json-export reports/newman-run.json
```
