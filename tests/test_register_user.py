import allure
from helpers import send_register_user_request, generate_new_user_data
from errors import EMAIL_ALREADY_EXESTS_ERROR

class TestRegisterUser:

    @allure.title('Проверка успешной регистрации пользователя')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_register_user_success(self):
        payload = generate_new_user_data()

        response = send_register_user_request(payload)
        response_data = response.json()

        assert response.status_code == 201
        assert 'access_token' in response_data
        assert 'id' in response_data['user']
        assert 'name' in response_data['user']
        assert 'email' in response_data['user']
        assert response_data['user']['email'] == payload['email']

    @allure.title('Проверка неуспешного создания пользователя, когда такой пользователь существует')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_register_user_with_exist_data_failed(self, registered_user):

        payload = {
            'email': registered_user['email'],
            'password': registered_user['password'],
            'submitPassword': registered_user['submitPassword']
        }

        response = send_register_user_request(payload)
        response_data = response.json()

        assert response.status_code == 400
        assert response_data['message'] == EMAIL_ALREADY_EXESTS_ERROR
