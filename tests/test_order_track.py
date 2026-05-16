import allure
import requests

from config import BASE_URL
from data.order_data import ORDER_PAYLOAD


class TestOrderTrack:

    @allure.title('Успешный запрос возвращает объект с заказом')
    def test_get_order_by_track_success(self):
        create_response = requests.post(f'{BASE_URL}/api/v1/orders', json=ORDER_PAYLOAD)
        assert create_response.status_code == 201
        track = create_response.json()['track']

        response = requests.get(f'{BASE_URL}/api/v1/orders/track', params={'t': track})

        assert response.status_code == 200
        assert 'order' in response.json()

    @allure.title('Ошибка при запросе без номера заказа')
    def test_get_order_without_track_number(self):
        response = requests.get(f'{BASE_URL}/api/v1/orders/track')

        assert response.status_code == 400
        assert response.json()['message'] == 'Недостаточно данных для поиска'

    @allure.title('Ошибка при запросе с несуществующим номером заказа')
    def test_get_order_with_nonexistent_track(self):
        response = requests.get(
            f'{BASE_URL}/api/v1/orders/track',
            params={'t': 999999999},
        )

        assert response.status_code == 404
        assert response.json()['message'] == 'Заказ не найден'
