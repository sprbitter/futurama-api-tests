# 🚀 Futurama API — Test Project

Проект автотестов для публичного REST API [futuramaapi.com](https://futuramaapi.com).
Реализован в учебно-демонстрационных целях как часть портфолио QA Automation Engineer.

## 📋 Что тестируется

| Группа | Endpoint / Сценарий | Описание |
| :--- | :--- | :--- |
| Characters | GET /api/characters/{id} | Получение персонажа по ID (параметризованный тест + Pydantic валидация) |
| Characters | GET /api/characters/{id} (Negative) | Проверка обработки несуществующего ID (статус 404) |
| Characters | GET /api/characters/random | Получение случайного персонажа |
| Characters | GET /api/characters | Получение списка персонажей (проверка пагинации) |
| Files | Download Image | Загрузка изображения персонажа по URL из модели |
| Users | POST /api/users | Регистрация нового пользователя (с генерацией данных через Faker) |
| Users | PUT /api/users/me | Обновление информации о текущем пользователе |
| Users | GET /api/users/me | Проверка корректности обновления профиля |
| Allure Demo | Broken Test | Демонстрация отображения упавших ассертов и шагов в отчёте Allure |

## 🛠 Стек

*   **Python 3.13+**
*   **pytest** — фреймворк тестирования
*   **httpx** — асинхронный HTTP-клиент
*   **Pydantic v2** — валидация и десериализация ответов API (`GetCharacterResponse`)
*   **datamodel-code-generator** — генерация Pydantic-моделей из OpenAPI спецификации
*   **Faker** — генерация реалистичных тестовых данных (`fakers.py`)
*   **Allure** — интерактивные отчеты о прохождении тестов (Epic, Feature, Story, Steps)
*   **JSON Schema** — дополнительная валидация структуры ответов
*   **python-dotenv** — управление переменными окружения (Base URL, credentials)

## 📁 Структура проекта

API_tests_project/
├── src/
│   ├── api/
│   │   ├── clients/          # Клиенты для взаимодействия с API
│   │   │   ├── characters.py # Методы работы с персонажами
│   │   │   ├── random.py     # Методы для получения случайных данных
│   │   │   └── users.py      # Методы работы с пользователями
│   │   ├── helpers/          # Вспомогательные утилиты
│   │   │   ├── api_client.py # Базовый HTTP-клиент
│   │   │   ├── downloads.py  # Утилиты для скачивания файлов
│   │   │   ├── fakers.py     # Обертка над Faker для генерации данных
│   │   │   └── model_generator.py # Скрипт генерации моделей из OpenAPI
│   │   └── models/           # Pydantic-модели (сгенерированы из OpenAPI)
│   │       └── api_models.py 
│   └── tests/                # Автотесты
│       ├── conftest.py       # Фикстуры pytest
│       ├── test_characters.py# Тесты персонажей (с Pydantic валидацией)
│       ├── test_random.py    # Тесты случайных данных
│       └── test_users.py     # Тесты пользователей
├── allure-results/           # Результаты для Allure (gitignored)
├── downloads/                # Папка для загруженных файлов
├── openapi.json              # Спецификация API
├── .env                      # Переменные окружения
├── requirements.txt
└── README.md

⚙️ Установка и запуск
Клонировать репозиторий
bash
git clone https://github.com/sprbitter/API_tests_project.git
cd API_tests_project
Создать виртуальное окружение и установить зависимости
bash
python -m venv .venv
source .venv/bin/activate  # Для Windows: .venv\Scripts\activate
pip install -r requirements.txt
Настроить окружение
Создайте файл .env в корне проекта и добавьте:
env
BASE_URL=https://futuramaapi.com
AUTOTEST_USERNAME=your_username
AUTOTEST_PASSWORD=your_password
Генерация моделей (опционально)
Если изменилась спецификация API, обновите Pydantic-модели:
bash

1
Запустить тесты
bash

1
Запустить тесты с генерацией Allure-отчёта
bash

12
📊 Отчёт Allure
После запуска allure serve откроется браузер с интерактивным отчётом:
Иерархия Epic → Feature → Story
Список пройденных / упавших тестов
Шаги выполнения каждого теста (Allure Steps)
Запрос и ответ API для каждого сценария
Ссылки на баги и тест-кейсы (через @allure.issue и @allure.testcase)
✅ Покрытые сценарии
Персонажи (Characters)
Получение персонажа по ID — параметризованная проверка для 3 разных персонажей с валидацией через Pydantic-модель GetCharacterResponse.
Негативная проверка по ID — проверка статуса 404 и сообщения об ошибке.
Получение списка персонажей — проверка пагинации (50 элементов).
Загрузка изображения — получение URL из модели, скачивание файла, проверка существования на диске.
Демонстрационный тест — test_broken_get_character_by_id для проверки отображения дефектов в Allure.
Случайные данные (Random)
Получение случайного персонажа — проверка статуса 200 для эндпоинта /api/characters/random.
Пользователи (Users)
Успешное создание пользователя — генерация уникальных email/username через Faker, проверка статуса 201.
Поиск созданного пользователя — проверка наличия пользователя в списке по username.
Обновление профиля — изменение имени, фамилии и отчества, проверка корректности через GET /me.

👤 Автор
Кирилл Забудский — QA Automation Engineer
Email: k.zabudskii@gmail.com
GitHub: sprbitter