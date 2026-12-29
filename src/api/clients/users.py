suffix_url = "/api/users"

def post_users(
        client,
        name: str,
        surname: str,
        middle_name: str,
        email: str,
        username: str,
        password: str,
        is_subscribed: bool = True
    ):
    """Отправляет POST-запрос для создания нового пользователя.

    :param client: Экземпляр HTTP-клиента для выполнения запроса.
    :param name: Имя пользователя.
    :param surname: Фамилия пользователя.
    :param middle_name: Отчество (второе имя) пользователя.
    :param email: Адрес электронной почты.
    :param username: Уникальный логин пользователя.
    :param password: Пароль учетной записи.
    :param is_subscribed: Статус подписки на рассылку (по умолчанию True).
    :return: Объект ответа от сервера с данными созданного пользователя.
    """
    json_body = {
        "name": name,
        "surname": surname,
        "middleName": middle_name,
        "email": email,
        "username": username,
        "password": password,
        "isSubscribed": is_subscribed
    }

    return client.post(suffix_url, json=json_body)

def get_users(client, username: str, page: int = 1, size: int = 50):
    """Получение информации о пользователе.

    :param client: Экземпляр HTTP-клиента для выполнения запроса.
    :param username: Логин (имя) запрашиваемого пользователя.
    :param page: Номер страницы пагинации (по умолчанию 1).
    :param size: Количество элементов на странице (по умолчанию 50).
    :return: Объект ответа от сервера с данными запрошенного пользователя.
    """
    params = {
        "query": username,
        "page": page,
        "size": size
    }
    return client.get(suffix_url, params=params)


def put_users(
        client,
        name: str,
        middlename: str,
        surname: str
    ):
    """Редактирование имени, фамилии и отчества пользователя.

    :param client: Экземпляр HTTP-клиента для выполнения запроса.
    :param name: Новое имя пользователя.
    :param middlename: Новое отчество (второе имя) пользователя.
    :param surname: Новая фамилия пользователя.
    :return: Объект ответа от сервера с обновленными данными пользователя.
    """
    json_body = {
        "name": name,
        "middleName": middlename,
        "surname": surname,
    }

    return client.put(suffix_url, json=json_body)

def get_users_me(client):
    """Получение информации по авторизованному пользователю.

    :return: Объект ответа от сервера с информацией о пользователе."""
    return client.get(f"{suffix_url}/me")