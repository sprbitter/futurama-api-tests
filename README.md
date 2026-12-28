# Futurama API Tests

Автотесты публичного REST API [futuramaapi.com](https://futuramaapi.com) на pytest и httpx. Учебно-демонстрационный проект для портфолио QA Automation Engineer.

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
| `test_get_characters_by_id` (3 набора: ID 1, 16, 425) | `GET /api/characters/{id}` | статус 200, схема `GetCharacterResponse`, имя персонажа |
| `test_negative_get_character_by_id` | `GET /api/characters/0` | статус 404, `detail == "Character not found"` |
| `test_get_character` | `GET /api/characters` | статус 200, 50 элементов на странице |
| `test_download_image` | `GET /api/characters/1`, затем URL изображения | файл появился в `downloads/` |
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
pip install "pydantic[email]" allure-pytest
```

Вторая команда `pip install` нужна, потому что этих пакетов пока нет в `requirements.txt`.

## Настройка

Создайте файл `.env` в корне проекта:

```env
BASE_URL=https://futuramaapi.com
AUTOTEST_USERNAME=your_username
AUTOTEST_PASSWORD=your_password
```

Нужна существующая учётная запись futuramaapi.com. `test_change_user` изменяет её профиль, поэтому используйте отдельный тестовый аккаунт. `test_create_user` при каждом запуске регистрирует нового пользователя и не удаляет его.

## Запуск

Команды выполняются из корня проекта.

```bash
pytest                                        # все тесты
pytest src/api/tests/test_characters.py       # один файл
pytest -k "not broken"                        # без намеренно падающего теста
```

Отчёт Allure (дополнительно нужен установленный [Allure CLI](https://allurereport.org/docs/install/)):

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

Разметка Allure есть во всех тестовых классах. Тела запросов и ответов к отчёту не прикладываются.

## Генерация моделей

После обновления `openapi.json`:

```bash
pip install datamodel-code-generator
python src/api/helpers/model_generator.py -i openapi.json -o src/api/models/api_models.py
```

## Известные ограничения

- Тесты работают с живым внешним API: нужен интернет, результат зависит от доступности и данных сервиса.
- Клиенты создаются при импорте тестовых классов, там же запрашивается токен. Если API или авторизация недоступны, pytest падает уже на этапе сбора тестов.
- `get_users` передаёт параметр `name`, а по `openapi.json` поиск идёт через `query`. Фильтр, вероятно, не применяется, и `test_create_user` может не найти пользователя на первой странице.
- URL получения токена задан в коде и не зависит от `BASE_URL`.
- Таймаут задан только в `test_random.py` (30 с), у остальных клиентов он отключён.
- Фикстура `api_client` из `conftest.py` не используется.
- Ссылки `@allure.testcase` и `@allure.issue` — заглушки.

## Автор

Кирилл Забудский, QA Automation Engineer
Email: k.zabudskii@gmail.com