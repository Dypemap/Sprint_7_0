import allure
import requests

from config import BASE_URL


class TestOrdersList:

    @allure.title('В ответе возвращается список заказов')
    def test_get_orders_list(self):
        response = requests.get(f'{BASE_URL}/api/v1/orders')

        assert response.status_code == 200
        assert 'orders' in response.json()
        assert isinstance(response.json()['orders'], list)
