import requests
import allure
from helpers.helpers_courier import generate_courier_data, generate_courier_no_login, generate_courier_no_password, register_new_courier
from urls import CREATE_COURIER_URL


class TestCreateCourier:

    @allure.title('Проверка создания курьера')
    def test_create_courier_success(self):
        
        payload = generate_courier_data()
        response = requests.post(
            CREATE_COURIER_URL,
            json=payload
        )

        assert response.status_code == 201
        assert response.json() == {"ok": True}
        
    @allure.title('Проверка повторного создания курьера с теми же данными')
    def test_create_courier_twice_error(self):
        
        payload = register_new_courier()
        response = requests.post(
            CREATE_COURIER_URL,
            json=payload
        )

        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."
      
    @allure.title('Проверка создания курьера с существующим логином')  
    def test_create_courier_same_login_error(self):
        
        courier = register_new_courier()
        payload = generate_courier_data()
        payload["login"] = courier["login"]

        response = requests.post(
            CREATE_COURIER_URL,
            json=payload
        )

        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."
     
    @allure.title('Проверка создания курьера без логина')   
    def test_create_courier_no_login(self):
        
        payload = generate_courier_no_login()
        response = requests.post(
                    CREATE_COURIER_URL,
                    json=payload
                )
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
        
    @allure.title('Проверка создания курьера без пароля')   
    def test_create_courier_no_password(self):
            
            payload = generate_courier_no_password()
            response = requests.post(
                        CREATE_COURIER_URL,
                        json=payload
                    )
            
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"