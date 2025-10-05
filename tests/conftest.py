import pytest
import requests
from helpers import unique_email, generate_random_string
from urls import URL_INGREDIENTS, URL_AUTH_USER, URL_AUTH_REGISTER


@pytest.fixture
def user():
    # Создает пользователя перед тестом и удаляет его после теста
    creds = _register_new_user_and_return_login_password()
    email, password, name, access, refresh = creds

    yield {
        "email": email,
        "password": password,
        "name": name,
        "accessToken": access,
        "refreshToken": refresh,
    }

    # teardown: удаляем пользователя по accessToken
    requests.delete(URL_AUTH_USER, headers={"Authorization": access})


@pytest.fixture
def ingredients_ids():
    # Возврат корректных ингред., для сбора заказа
    resp = requests.get(URL_INGREDIENTS)
    body = resp.json()
    items = body.get("data") or body.get("ingredients") or []
    ids = [i.get("_id") or i.get("id") for i in items if (i.get("_id") or i.get("id"))]
    return ids


# метод регистрации нового пользователя возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def _register_new_user_and_return_login_password():
    email = unique_email()
    password = generate_random_string(10)
    name = generate_random_string(8).title()

    # собираем тело запроса
    payload = {
        "email": email,
        "password": password,
        "name": name
    }

    # отправляем запрос на регистрацию юзера и сохраняем ответ в переменную response
    response = requests.post(URL_AUTH_REGISTER, data=payload)

    if response.status_code == 200 and response.json().get("success") is True:
        body = response.json()
        access = body.get("accessToken")
        refresh = body.get("refreshToken")
        return [email, password, name, access, refresh]

    return []