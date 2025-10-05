import requests
import allure
from tests.helpers import BASE_URL


@allure.suite("Orders")
@allure.feature("Get user orders")
class TestGetUserOrders:

    @allure.story("Authorized")
    @allure.title("Получить заказы пользователя (авторизован)")
    def test_get_user_orders_authorized(self, user, ingredients_ids):
        requests.post(
            f"{BASE_URL}/orders",
            json={"ingredients": ingredients_ids[:2]},
            headers={"Authorization": user["accessToken"]},
        )

        resp = requests.get(f"{BASE_URL}/orders", headers={"Authorization": user["accessToken"]})
        body = resp.json()

        assert resp.status_code == 200 and body.get("success") is True and body.get("orders") and len(body["orders"]) >= 1

    @allure.story("Unauthorized")
    @allure.title("Получить заказы пользователя (без авторизации) → 401")
    def test_get_user_orders_unauthorized(self):
        resp = requests.get(f"{BASE_URL}/orders")
        body = resp.json()
        assert resp.status_code == 401 and body.get("success") is False and body.get("message") == "You should be authorised"
