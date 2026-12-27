import requests
import allure
from urls import LOGIN_COURIER_URL
from helpers.helpers_login import courier_login_success, courier_login_no_login, courier_login_no_password, courier_login_wrong_login, courier_login_wrong_password, courier_login_nonexistent

class TestCourierLogin:
    
    @allure.title('Проверка входа курьера')
    def test_login_courier_success(self):
        
        payload = courier_login_success()
        response = requests.post(
            LOGIN_COURIER_URL,
            json=payload
        )

        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    
    @allure.title('Проверка входа курьера без логина')    
    def test_login_courier_no_login(self):
        payload = courier_login_no_login()

        response = requests.post(
            LOGIN_COURIER_URL,
            json=payload,
            timeout=30
        )

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"


    @allure.title('Проверка входа курьера без пароля')
    def test_login_courier_no_password(self):
        payload = courier_login_no_password()

        response = requests.post(
            LOGIN_COURIER_URL,
            json=payload,
            timeout=30
        )

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"


    @allure.title('Проверка входа курьера с некорректным логином')
    def test_login_courier_wrong_login(self):
        payload = courier_login_wrong_login()

        response = requests.post(
            LOGIN_COURIER_URL,
            json=payload,
            timeout=30
        )

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title('Проверка входа курьера с некорректным паролем')
    def test_login_courier_wrong_password(self):
        payload = courier_login_wrong_password()

        response = requests.post(
            LOGIN_COURIER_URL,
            json=payload,
            timeout=30
        )

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title('Проверка входа курьера с несуществующими данными')
    def test_login_courier_nonexistent(self):
        payload = courier_login_nonexistent()

        response = requests.post(
            LOGIN_COURIER_URL,
            json=payload,
            timeout=30
        )

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
        
        