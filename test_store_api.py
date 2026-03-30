import time
import allure
from store_api import StoreApi
from models import OrderModel


@allure.feature("Store")
@allure.story("Получение инвентаря")
def test_get_inventory():
    api = StoreApi()
    response = api.get_inventory()

    assert response.status_code == 200


@allure.feature("Store")
@allure.story("Создание заказа")
def test_create_order():
    api = StoreApi()

    order = OrderModel(
        id=int(time.time()),
        petId=1,
        quantity=2,
        shipDate="2025-01-01T10:00:00.000Z",
        status="placed",
        complete=True
    )

    response = api.create_order(order.model_dump())
    assert response.status_code == 200


@allure.feature("Store")
@allure.story("Получение заказа")
def test_get_order():
    api = StoreApi()
    order_id = int(time.time())

    order = OrderModel(
        id=order_id,
        petId=2,
        quantity=1,
        shipDate="2025-01-01T11:00:00.000Z",
        status="approved",
        complete=False
    )

    api.create_order(order.model_dump())
    response = api.get_order(order_id)

    assert response.status_code == 200
    assert response.json()["id"] == order_id


@allure.feature("Store")
@allure.story("Удаление заказа")
def test_delete_order():
    api = StoreApi()
    order_id = int(time.time())

    order = OrderModel(
        id=order_id,
        petId=3,
        quantity=1,
        shipDate="2025-01-01T12:00:00.000Z",
        status="delivered",
        complete=True
    )

    api.create_order(order.model_dump())
    response = api.delete_order(order_id)

    assert response.status_code == 200