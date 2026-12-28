from faker import Faker

class Fake:
    """
    Класс для генерации случайных тестовых данных с использованием библиотеки Faker.
    """
    def __init__(self, faker: Faker):
        """
        :param faker: Экземпляр класса Faker, который будет использоваться для генерации данных.
        """
        self.faker = faker

    def email(self) -> str:
        """
        Генерирует случайный email.

        :return: Случайный email.
        """
        return self.faker.email()

    def username(self) -> str:
        """
        Генерирует случайного username.

        :return: Случайный username.
        """
        return self.faker.user_name()

    def name(self):
        """
        Генерирует случайное имя.

        :return: Случайное имя.
        """
        return self.faker.first_name()

    def surname(self) -> str:
        """
        Генерирует случайную фамилию.

        :return: Случайная фамилия.
        """
        return self.faker.last_name()

    def middle_name(self) -> str:
        """
        Генерирует случайное отчество.

        :return: Случайное отчество.
        """
        return self.faker.first_name()

fake = Fake(faker=Faker())