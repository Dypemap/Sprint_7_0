import allure
import requests

from config import BASE_URL
class TestCourierDelete:

    @allure.title('Успешное удаление курьера возвращает ok:true')
    def test_delete_courier_success(self, courier_id):
        response = requests.delete(f'{BASE_URL}/api/v1/courier/{courier_id}')

        assert response.status_code == 200
        assert response.json() == {'ok': True}

    @allure.title('Ошибка при удалении курьера без id')
    def test_delete_courier_without_id(self):
        response = requests.delete(f'{BASE_URL}/api/v1/courier/')

        assert response.status_code == 404

    @allure.title('Ошибка при удалении курьера с несуществующим id')
    def test_delete_courier_with_nonexistent_id(self):
        response = requests.delete(f'{BASE_URL}/api/v1/courier/999999999')

        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id нет.'

    @allure.title('Повторное удаление курьера возвращает ошибку')
    def test_delete_courier_twice(self, courier_id):
        requests.delete(f'{BASE_URL}/api/v1/courier/{courier_id}')

        response = requests.delete(f'{BASE_URL}/api/v1/courier/{courier_id}')

        assert response.status_code == 404
        assert response.json()['message'] == 'Курьера с таким id нет.'
