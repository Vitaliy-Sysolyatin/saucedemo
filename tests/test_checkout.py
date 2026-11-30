
import allure
import pytest

from config import CHECKOUT_DATA, STANDARD_USER
from pages.login_page import LoginPage
from models.value_objects import CheckoutData


def open_checkout(browser):
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)

    return (
        inventory_page
        .add_product("Sauce Labs Backpack")
        .open_cart()
        .checkout()
    )


@allure.feature("Оформление заказа")
@allure.story("Валидация формы")
@allure.title("Без имени нельзя продолжить оформление")
def test_checkout_required_first_name(browser):
    """Пустая форма оформления показывает ошибку обязательного имени."""
    checkout_page = open_checkout(browser)
    checkout_page.submit()

    assert checkout_page.get_error_message() == "Error: First Name is required"


@allure.feature("Оформление заказа")
@allure.story("Успешное оформление")
@allure.title("Пользователь может завершить заказ")
def test_complete_checkout(browser):
    """Название и цена сохраняются до обзора заказа, затем появляется подтверждение."""
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)

    overview_page = (
        inventory_page
        .add_product("Sauce Labs Backpack")
        .open_cart()
        .checkout()
        .fill_information(CHECKOUT_DATA)
        .continue_to_overview()
    )

    assert overview_page.get_product_names() == ["Sauce Labs Backpack"]
    assert overview_page.get_product_prices() == ["$29.99"]

    complete_page = overview_page.finish()

    assert complete_page.get_confirmation_message() == "Thank you for your order!"


@allure.feature("Навигация")
@allure.story("Выход из аккаунта")
@allure.title("Выход возвращает на страницу авторизации")
def test_logout(browser):
    """Выход из каталога возвращает пользователя на страницу входа."""
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)
    login_page = inventory_page.logout()

    assert login_page.is_loaded()
    assert browser.current_url.rstrip("/") == "https://www.saucedemo.com"


@pytest.mark.parametrize(
    ("data", "error"),
    [
        pytest.param(CheckoutData("Test", "", "12345"),
                     "Error: Last Name is required", id="last_name"),
        pytest.param(CheckoutData("Test", "User", ""),
                     "Error: Postal Code is required", id="postal_code"),
    ],
)
@allure.title("Обязательные поля оформления заказа")
def test_checkout_required_fields(browser, data, error):
    """Без фамилии или индекса продолжить оформление нельзя."""
    checkout_page = open_checkout(browser)
    checkout_page.fill_information(data).submit()

    assert checkout_page.get_error_message() == error
    assert checkout_page.is_loaded()
