"""Создаёт тестового пользователя и сохраняет его данные в .env."""
import secrets
from pathlib import Path

import httpx

BASE_URL = "https://futuramaapi.com"
ENV_FILE = Path(__file__).parent / ".env"

# Не затираем существующий аккаунт
if ENV_FILE.exists():
    raise SystemExit("Файл .env уже есть. Удалите его, если нужен новый пользователь.")

username = "autotest_" + secrets.token_hex(4)
password = secrets.token_urlsafe(12)

# 1. Регистрируем пользователя
response = httpx.post(f"{BASE_URL}/api/users", timeout=30, json={
    "name": "Test",
    "surname": "User",
    "middleName": "Demo",
    "email": f"{username}@example.com",
    "username": username,
    "password": password,
    "isSubscribed": False,
})

if response.status_code != 201:
    raise SystemExit(f"Ошибка регистрации: {response.status_code} {response.text}")

# 2. Сохраняем данные в .env
ENV_FILE.write_text(
    f"BASE_URL={BASE_URL}\n"
    f"AUTOTEST_USERNAME={username}\n"
    f"AUTOTEST_PASSWORD={password}\n",
    encoding="utf-8",
)

print(f"Готово: пользователь {username} сохранён в .env")
