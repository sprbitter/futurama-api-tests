import os

import allure
from dotenv import load_dotenv

from src.api.clients.users import post_users, get_users, put_users, get_users_me
from src.api.helpers.api_client import get_client
from src.api.helpers.fakers import fake


@allure.epic("Сервис Пользователи [Users]")
@allure.feature("Управление пользователями")
class TestUsers:

    load_dotenv()
    client = get_client(username=os.getenv("AUTOTEST_USERNAME"), password=os.getenv("AUTOTEST_PASSWORD"))

    @allure.story("Создание пользователя")
    @allure.title("Регистрация нового пользователя")
    @allure.tag("API")
    def test_create_user(self):
        """Проверка создания пользователя."""

        with allure.step("Сгенерируем email и username"):
            email = fake.email()
            username = fake.username()

        with allure.step(f"Отправим POST-запрос на создание пользователя {username}"):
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

        with allure.step("Проверим, что статус ответа 201"):
            assert response.status_code == 201

        with allure.step(f"Найдём пользователя {username} в списке"):
            user_response = get_users(self.client, username=username)
            assert next((user for user in user_response.json()["items"] if user["username"] == username), None), (
                f"Пользователь {username} не был создан")

    @allure.story("Редактирование профиля")
    @allure.title("Изменение имени, фамилии и отчества")
    @allure.tag("API")
    def test_change_user(self):
        """Изменяет информацию о пользователе"""

        with allure.step("Сгенерируем новые имя, фамилию и отчество"):
            new_name = fake.name()
            new_surname = fake.surname()
            new_middle_name = fake.middle_name()

        with allure.step("Отправим PUT-запрос на изменение профиля"):
            change_response = put_users(self.client, new_name, new_middle_name, new_surname)

        with allure.step("Проверим, что статус ответа 200"):
            assert change_response.status_code == 200

        with allure.step("Получим профиль текущего пользователя"):
            user_info = get_users_me(self.client)

        with allure.step("Проверим, что данные профиля обновились"):
            assert user_info.json()["name"] == new_name
            assert user_info.json()["surname"] == new_surname
            assert user_info.json()["middleName"] == new_middle_name
