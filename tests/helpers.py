import random
import string
import requests

BASE_URL = "https://stellarburgers.nomoreparties.site/api"


def generate_random_string(length):
    alphabet = string.ascii_lowercase + string.digits
    random_string = ''.join(random.choice(alphabet) for i in range(length))
    return random_string


def unique_email(domain="mail.ru"):
    return f"auto_{generate_random_string(12)}@{domain}"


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
    response = requests.post(f"{BASE_URL}/auth/register", data=payload)

    if response.status_code == 200 and response.json().get("success") is True:
        body = response.json()
        access = body.get("accessToken")
        refresh = body.get("refreshToken")
        return [email, password, name, access, refresh]

    return []
