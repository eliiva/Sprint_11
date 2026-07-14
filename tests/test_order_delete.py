import allure
from helpers import send_create_order_request, send_delete_order_request
from data import CREATE_ORDER_PAYLOAD

class TestOrderDelete:

    @allure.title('Успешное удаление объявления')
    def test_delete_order_success(self, registered_user):
        token = registered_user['access_token'] 
        create_response = send_create_order_request(CREATE_ORDER_PAYLOAD, token)
        order_id = create_response.json()['id']


        delete_response = send_delete_order_request(token, order_id)
        delete_response_data = delete_response.json()

        assert delete_response.status_code == 200
        assert delete_response_data['message'] == 'Объявление удалено успешно'
