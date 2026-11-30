import allure

from config import STANDARD_USER
from pages.login_page import LoginPage


@allure.title("Два товара сохраняют свои названия и цены в корзине")
def test_cart_multiple_products_and_prices(browser):
    """Названия и цены двух выбранных товаров совпадают с каталогом."""
    inventory = LoginPage(browser).load().login(STANDARD_USER)
    products = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    prices = [inventory.get_product_price(name) for name in products]
    for name in products:
        inventory.add_product(name)

    cart = inventory.open_cart()

    assert cart.get_product_names() == products
    assert cart.get_product_prices() == prices
    assert cart.get_product_price(products[1]) == prices[1]


@allure.title("Удаление из корзины сохраняет оставшийся товар")
def test_remove_products_from_cart(browser):
    """Можно удалить выбранный товар, затем последний и вернуться в каталог."""
    inventory = LoginPage(browser).load().login(STANDARD_USER)
    cart = (
        inventory.add_product("Sauce Labs Backpack")
        .add_product("Sauce Labs Bike Light")
        .open_cart()
    )

    cart.remove_product("Sauce Labs Backpack")
    assert cart.get_product_names() == ["Sauce Labs Bike Light"]
    cart.remove_product("Sauce Labs Bike Light")
    assert cart.get_product_names() == []
    assert cart.continue_shopping().get_cart_count() == 0
