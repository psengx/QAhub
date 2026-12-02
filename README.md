# КТ4 (КТ3 lxp) Petstore API testing

Проект содержит 8 API-тестов для [Petstore Swagger API](https://petstore.swagger.io/):
- 4 операции для `user`: POST, GET, PUT, DELETE;
- 4 операции для `store`: GET inventory, POST order, GET order, DELETE order.

## Установка

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск тестов

Из корня проекта:

```bash
python -m pytest -v
```
