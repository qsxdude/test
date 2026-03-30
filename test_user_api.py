import time
import allure
from user_api import UserApi
from models import UserModel


@allure.feature("User")
@allure.story("Создание пользователя")
def test_create_user():
    api = UserApi()
    username = f"user_{int(time.time())}"

    user = UserModel(
        id=int(time.time()),
        username=username,
        firstName="Ivan",
        lastName="Ivanov",
        email="ivan@test.com",
        password="12345",
        phone="79999999999",
        userStatus=1
    )

    response = api.create_user(user.model_dump())
    assert response.status_code == 200


@allure.feature("User")
@allure.story("Получение пользователя")
def test_get_user():
    api = UserApi()
    username = f"user_{int(time.time())}"

    user = UserModel(
        id=int(time.time()),
        username=username,
        firstName="Petr",
        lastName="Petrov",
        email="petr@test.com",
        password="12345",
        phone="78888888888",
        userStatus=1
    )

    api.create_user(user.model_dump())
    response = api.get_user(username)

    assert response.status_code == 200
    assert response.json()["username"] == username


@allure.feature("User")
@allure.story("Обновление пользователя")
def test_update_user():
    api = UserApi()
    username = f"user_{int(time.time())}"

    user = UserModel(
        id=int(time.time()),
        username=username,
        firstName="Old",
        lastName="Name",
        email="old@test.com",
        password="12345",
        phone="77777777777",
        userStatus=1
    )

    api.create_user(user.model_dump())

    updated_user = UserModel(
        id=user.id,
        username=username,
        firstName="New",
        lastName="Name",
        email="new@test.com",
        password="54321",
        phone="76666666666",
        userStatus=2
    )

    response = api.update_user(username, updated_user.model_dump())
    assert response.status_code == 200


@allure.feature("User")
@allure.story("Удаление пользователя")
def test_delete_user():
    api = UserApi()
    username = f"user_{int(time.time())}"

    user = UserModel(
        id=int(time.time()),
        username=username,
        firstName="Delete",
        lastName="User",
        email="delete@test.com",
        password="12345",
        phone="75555555555",
        userStatus=1
    )

    api.create_user(user.model_dump())
    response = api.delete_user(username)

    assert response.status_code == 200