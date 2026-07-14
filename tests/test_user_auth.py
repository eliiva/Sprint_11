import allure
from helpers import send_singin_user_request

class TestUserAuth:
    
    @allure.title('Проверка успешной авторизации пользователя')
    @allure.description('Отправляем запрос и проверяем статус и содержимое ответа')
    def test_user_auth_success(self, registered_user):
        payload = {
            'email': registered_user['email'],
            'password': registered_user['password']
        }

        response = send_singin_user_request(payload)
        response_data = response.json()

        assert response.status_code == 201
        assert 'token' in response_data
        assert 'id' in response_data['user']
        assert 'name' in response_data['user']
        assert 'email' in response_data['user']
        assert response_data['user']['email'] == payload['email']
        assert response_data['user']['avatar'] is None
        assert response_data['user']['admin'] is False
