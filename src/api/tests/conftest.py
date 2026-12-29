import os

import pytest
from dotenv import load_dotenv

from src.api.helpers.api_client import get_client
from src.api.helpers.fakers import fake

load_dotenv()

TIMEOUT = 30

@pytest.fixture(scope="session")
def api_client():
    """HTTP-клиент без авторизации."""
    with get_client(timeout=TIMEOUT) as client:
        yield client

@pytest.fixture(scope="session")
def auth_client():
    """HTTP-клиент с токеном тестового пользователя."""
    username = os.getenv("AUTOTEST_USERNAME")
    password = os.getenv("AUTOTEST_PASSWORD")
    if not username or not password:
        pytest.fail("Задайте AUTOTEST_USERNAME и AUTOTEST_PASSWORD в .env")
    with get_client(username, password, timeout=TIMEOUT) as client:
        yield client

@pytest.fixture
def new_user_data():
    """Данные для регистрации нового пользователя."""
    return {
        "name": fake.name(),
        "surname": fake.surname(),
        "middle_name": fake.middle_name(),
        "email": fake.email(),
        "username": fake.username(),
        "password": "qwerty123",
        "is_subscribed": False,
    }

@pytest.fixture
def profile_data():
    """Новые имя, фамилия и отчество для профиля."""
    return {
        "name": fake.name(),
        "surname": fake.surname(),
        "middlename": fake.middle_name(),
    }