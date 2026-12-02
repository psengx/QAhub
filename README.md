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

## Allure-отчёт

Сохранить результаты тестирования:

```bash
python -m pytest --alluredir=allure-results
```

Открыть отчёт на http://localhost:39589:

```bash
allure serve allure-results
```

### Скриншот отчёта:
![screenshot](image.png)

## Pydantic

Модели `User` и `Order` находятся в `api_testing/models.py`.
Тестовые данные создаются через эти модели, проходят валидацию и
преобразуются в JSON с помощью `model_dump(mode="json")`.