import allure
from helpers import send_create_order_request
from data import CREATE_ORDER_PAYLOAD

class TestOrderCreate:
      
    @allure.title('Успешное создание объявления')
    def test_create_listing_success(self, registered_user, orders_for_delete):
        payload = CREATE_ORDER_PAYLOAD
        token = registered_user['access_token'] 

        response = send_create_order_request(payload, token)
        response_data = response.json()

        order_id = response_data['id']
        orders_for_delete.append(order_id)
    
        assert response.status_code == 201
        assert 'id' in response_data
        assert 'name' in response_data
        assert response_data['name'] == payload['name']
        assert 'category' in response_data
        assert response_data['category'] == payload['category']
        assert 'condition' in response_data
        assert response_data['condition'] == payload['condition']
        assert 'city' in response_data
        assert response_data['city'] == payload['city']
        assert 'description' in response_data
        assert response_data['description'] == payload['description']
        assert 'price' in response_data
        assert response_data['price'] == payload['price']
        assert 'owner' in response_data
        assert response_data['owner'] == registered_user['id'] 
        assert 'updatedAt' in response_data
        assert 'createdAt' in response_data
        assert response_data['img1'] is None
        assert response_data['img2'] is None
        assert response_data['img3'] is None
        assert response_data['isFavorite'] is None
