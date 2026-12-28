import os

from dotenv import load_dotenv

from src.api.clients.users import post_users, get_users, put_users, get_users_me
from src.api.helpers.api_client import get_client
from src.api.helpers.fakers import fake


class TestUsers:

    load_dotenv()
    client = get_client(username=os.getenv("AUTOTEST_USERNAME"), password=os.getenv("AUTOTEST_PASSWORD"))

    def test_create_user(self):
        """Проверка создания пользователя."""

        email = fake.email()
        username = fake.username()

        response = post_users(
            self.client,
            name="Алексей",
            surname="Сидоров",
            middle_name="Владимирович",
            email=email,
            username=username,
            password="MyP@ssw0rd456",
            is_subscribed=False,
        )
        assert response.status_code == 201
        user_response = get_users(self.client, username=username)

        assert next((user for user in user_response.json()["items"] if user["username"] == username), None), (
            f"Пользователь {username} не был создан")

    def test_change_user(self):
        """Изменяет информацию о пользователе"""

        new_name = fake.name()
        new_surname = fake.surname()
        new_middle_name = fake.middle_name()

        change_response = put_users(self.client, new_name, new_middle_name, new_surname)

        assert change_response.status_code == 200

        user_info = get_users_me(self.client)

        assert user_info.json()["name"] == new_name
        assert user_info.json()["surname"] == new_surname
        assert user_info.json()["middleName"] == new_middle_name