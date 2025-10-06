import requests
import allure

from helpers import unique_email, generate_random_string
from urls import URL_AUTH_USER


@allure.suite("Auth")
@allure.feature("User profile update")
class TestUserPatchAuthorized:
    @allure.story("Authorized")
    @allure.title("Изменение name с авторизацией")
    def test_patch_name_authorized(self, user):
        new_name = f"User_{generate_random_string(6)}"
        resp = requests.patch(
            URL_AUTH_USER,
            json={"name": new_name},
            headers={"Authorization": user["accessToken"]},
        )
        body = resp.json()
        assert resp.status_code == 200 and body.get("success") is True and body.get("user", {}).get("name") == new_name

    @allure.story("Authorized")
    @allure.title("Изменение email с авторизацией")
    def test_patch_email_authorized(self, user):
        new_email = unique_email()
        resp = requests.patch(
            URL_AUTH_USER,
            json={"email": new_email},
            headers={"Authorization": user["accessToken"]},
        )
        body = resp.json()
        assert resp.status_code == 200 and body.get("success") is True and body.get("user", {}).get("email") == new_email

    @allure.story("Authorized")
    @allure.title("Изменение password")
    def test_patch_password_authorized(self, user):
        new_password = generate_random_string(10)
        resp = requests.patch(
            URL_AUTH_USER,
            json={"password": new_password},
            headers={"Authorization": user["accessToken"]},
        )
        body = resp.json()
        assert resp.status_code == 200 and body.get("success") is True

    @allure.story("Unauthorized")
    @allure.title("Изменение name без авторизации")
    def test_patch_name_unauthorized(self):
        resp = requests.patch(URL_AUTH_USER, json={"name": "NoAuth"})
        body = resp.json()
        assert resp.status_code == 401 and body.get("success") is False and body.get(
            "message") == "You should be authorised"

    @allure.story("Unauthorized")
    @allure.title("Изменение email без авторизации")
    def test_patch_email_unauthorized(self):
        resp = requests.patch(URL_AUTH_USER, json={"email": unique_email()})
        body = resp.json()
        assert resp.status_code == 401 and body.get("success") is False and body.get(
            "message") == "You should be authorised"

    @allure.story("Unauthorized")
    @allure.title("Изменение password без авторизации")
    def test_patch_password_unauthorized(self):
        resp = requests.patch(URL_AUTH_USER, json={"password": generate_random_string(10)})
        body = resp.json()
        assert resp.status_code == 401 and body.get("success") is False and body.get(
            "message") == "You should be authorised"
