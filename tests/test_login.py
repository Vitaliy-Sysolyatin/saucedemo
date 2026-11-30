
import allure
import pytest

from config import LOCKED_OUT_USER, STANDARD_USER
from models.value_objects import UserCredentials
from pages.login_page import LoginPage


INVALID_CREDENTIALS = [
    pytest.param(
        UserCredentials("standard_user", "wrong_password"),
        id="wrong_password",
    ),
    pytest.param(
        UserCredentials("unknown_user", "secret_sauce"),
        id="unknown_user",
    ),
]


@allure.feature("Авторизация")
@allure.story("Успешная авторизация")
@allure.title("Успешная авторизация")
def test_successful_login(browser):
    """Корректные учетные данные открывают загруженный каталог товаров."""
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)

    assert inventory_page.is_loaded()
    assert browser.current_url.endswith("/inventory.html")


@allure.feature("Авторизация")
@allure.story("Негативная авторизация")
@allure.title("Неверные данные не позволяют войти")
@pytest.mark.parametrize("credentials", INVALID_CREDENTIALS)
def test_invalid_credentials(browser, credentials):
    """Неверный пароль или неизвестный пользователь вызывают ошибку входа."""
    login_page = LoginPage(browser).load().login(credentials)

    assert (
        login_page.get_error_message()
        == "Epic sadface: Username and password do not match any user in this service"
    )


@allure.feature("Авторизация")
@allure.story("Негативная авторизация")
@allure.title("Заблокированный пользователь не может войти")
def test_locked_out_user(browser):
    """Для заблокированного пользователя отображается сообщение о блокировке."""
    login_page = LoginPage(browser).load().login(LOCKED_OUT_USER)

    assert login_page.get_error_message() == (
        "Epic sadface: Sorry, this user has been locked out."
    )


@allure.feature("Авторизация")
@allure.story("Валидация формы")
@allure.title("Пустое имя пользователя вызывает ошибку")
def test_empty_username(browser):
    """Отправка пустой формы показывает обязательность имени пользователя."""
    login_page = LoginPage(browser).load()
    login_page.login(UserCredentials("", ""))

    assert login_page.get_error_message() == "Epic sadface: Username is required"


@allure.feature("Авторизация")
@allure.story("Валидация формы")
@allure.title("Пустой пароль вызывает ошибку")
def test_empty_password(browser):
    """При заполненном имени и пустом пароле отображается ошибка пароля."""
    login_page = LoginPage(browser).load()
    login_page.login(UserCredentials("standard_user", ""))

    assert login_page.get_error_message() == "Epic sadface: Password is required"
