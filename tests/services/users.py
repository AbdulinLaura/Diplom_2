import requests

from helpers import unique_email, generate_random_string
from urls import URL_AUTH_REGISTER


# метод регистрации нового пользователя возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def register_new_user_and_return_login_password():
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