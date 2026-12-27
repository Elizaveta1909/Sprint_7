import requests
import allure
from urls import SEE_ORDER_LIST


class TestOrderList:

    @allure.title('Проверка вывода списка заказов')
    def test_get_order_list_success(self):
        response = requests.get(
                SEE_ORDER_LIST
            )

        assert response.status_code == 200
        assert isinstance(response.json()["orders"], list)