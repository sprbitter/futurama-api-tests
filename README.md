# Futurama API Tests

Автотесты публичного REST API [futuramaapi.com](https://futuramaapi.com) на pytest и httpx. 
Учебно-демонстрационный проект для портфолио QA Automation Engineer.

## Стек

- Python 3.11+
- pytest
- httpx (синхронный клиент)
- Pydantic v2: валидация ответа с персонажем
- datamodel-code-generator: генерация моделей из `openapi.json`
- Faker: тестовые данные
- Allure: отчёты
- python-dotenv: переменные окружения

## Тесты

| Тест | Запрос | Проверки |
|---|---|---|
| `test_get_characters_by_id` (параметризирован) | `GET /api/characters/{id}` | статус 200, схема `GetCharacterResponse`, имя персонажа |
| `test_negative_get_character_by_id` | `GET /api/characters/0` | статус 404, `detail == "Character not found"` |
| `test_get_character` | `GET /api/characters` | статус 200, 50 элементов на странице |
| `test_download_image` | `GET /api/characters/1` | файл появился в `downloads/` |
| `test_broken_get_character_by_id` | `GET /api/characters/0` | **намеренно падает** (демонстрация ошибки в Allure) |
| `test_get_random_characters` | `GET /api/random/character` | статус 200 |
| `test_create_user` | `POST /api/users`, `GET /api/users` | статус 201, пользователь есть в списке |
| `test_change_user` | `PUT /api/users`, `GET /api/users/me` | статус 200, новые имя, фамилия и отчество сохранены |

Всего 10 тест-кейсов с учётом параметризации.

## Структура

```
.
├── src/api/
│   ├── clients/              # функции-обёртки над эндпоинтами
│   │   ├── characters.py
│   │   ├── random.py
│   │   └── users.py
│   ├── helpers/
│   │   ├── api_client.py     # HTTP-клиент и получение токена
│   │   ├── downloads.py      # сохранение файлов
│   │   ├── fakers.py         # обёртка над Faker
│   │   └── model_generator.py
│   ├── models/api_models.py  # сгенерированные модели, вручную не править
│   └── tests/
│       ├── conftest.py
│       ├── test_characters.py
│       ├── test_random.py
│       └── test_users.py
├── openapi.json              # спецификация API
└── requirements.txt
```

## Установка

```bash
git clone https://github.com/sprbitter/futurama-api-tests.git
cd futurama-api-tests
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

Команды выполняются из корня проекта.

```bash
pytest                                        # все тесты
python -m pytest -v -s                        # все тесты 
pytest src/api/tests/test_characters.py       # один файл
```

Отчёт Allure:

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

Разметка Allure есть во всех тестовых классах. 
Тела запросов и ответов к отчёту не прикладываются.

## Генерация моделей

После обновления `openapi.json`:

```bash
pip install datamodel-code-generator
python src/api/helpers/model_generator.py -i openapi.json -o src/api/models/api_models.py
```


## Автор

Кирилл Забудский, QA Automation Engineer
Email: k.zabudskii@gmail.com
GitHub: [sprbitter](https://github.com/sprbitter)
