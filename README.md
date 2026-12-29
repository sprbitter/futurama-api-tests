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

Всего 10 тест-кейсов.

**Персонажи**
- `test_get_characters_by_id`:
  статус, схема, имя (3 набора)
- `test_negative_get_character_by_id`:
  несуществующий ID, 404
- `test_get_character`:
  список из 50 элементов
- `test_download_image`:
  скачивание изображения
- `test_broken_get_character_by_id`:
  демо ожидаемого падения (`xfail`)

**Случайные данные**
- `test_get_random_characters`:
  статус 200

**Пользователи**
- `test_create_user`:
  регистрация и поиск в списке
- `test_change_user`:
  изменение ФИО и проверка профиля

## Фикстуры

- `api_client`: клиент без авторизации
- `auth_client`: клиент с токеном
- `new_user_data`: данные для регистрации
- `profile_data`: новые ФИО для профиля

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
├── create_user.py            # создание тестового аккаунта
├── .env.example              # шаблон настроек
├── openapi.json              # спецификация API
└── requirements.txt
```

## Быстрый старт

```bash
git clone https://github.com/sprbitter/futurama-api-tests.git
cd futurama-api-tests
python3 -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python create_user.py
pytest -v -s
```

`create_user.py` регистрирует тестового пользователя и сохраняет его данные в `.env`. 
Если `.env` уже есть, скрипт его не меняет. 

Если аккаунт уже есть, вместо запуска скрипта скопируйте
`.env.example` в `.env` и впишите логин и пароль.

## Запуск

Команды выполняются из корня проекта.

```bash
pytest -v -s                                   # все тесты
pytest src/api/tests/test_users.py             # один файл
```

Отчёт Allure (для просмотра нужен
[Allure CLI](https://allurereport.org/docs/install/)):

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