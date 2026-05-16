import pytest
import requests

from config import BASE_URL
from helpers.courier_helper import (
    delete_courier_by_login_password,
    register_new_courier_and_return_login_password,
)


@pytest.fixture
def courier_credentials():
    login_pass = register_new_courier_and_return_login_password()
    assert login_pass, 'Не удалось зарегистрировать курьера'
    yield login_pass
    delete_courier_by_login_password(login_pass[0], login_pass[1])


@pytest.fixture
def courier_id(courier_credentials):
    login, password = courier_credentials[0], courier_credentials[1]
    response = requests.post(
        f'{BASE_URL}/api/v1/courier/login',
        json={'login': login, 'password': password},
    )
    assert response.status_code == 200
    return response.json()['id']
