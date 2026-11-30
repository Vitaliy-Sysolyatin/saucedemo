
import allure
import pytest

from config import STANDARD_USER
from pages.login_page import LoginPage


@allure.feature("Товары")
@allure.story("Каталог")
@allure.title("В каталоге отображаются товары")
def test_inventory_products(browser):
    """После входа каталог содержит шесть товаров с непустыми названиями."""
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)

    names = inventory_page.get_product_names()

    assert len(names) == 6
    assert all(names)


@pytest.mark.parametrize(
    ("sort_value", "reverse"),
    [
        pytest.param("az", False, id="name_a_to_z"),
        pytest.param("za", True, id="name_z_to_a"),
    ],
)
@allure.feature("Товары")
@allure.story("Сортировка")
@allure.title("Сортировка товаров по названию")
def test_sort_by_name(browser, sort_value, reverse):
    """В каталоге остаются те же шесть названий в выбранном порядке."""
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)
    names = inventory_page.get_product_names()
    assert len(names) == 6
    inventory_page.sort(sort_value)

    assert inventory_page.get_product_names() == sorted(names, reverse=reverse)


@pytest.mark.parametrize(
    ("sort_value", "reverse"),
    [
        pytest.param("lohi", False, id="price_low_to_high"),
        pytest.param("hilo", True, id="price_high_to_low"),
    ],
)
@allure.feature("Товары")
@allure.story("Сортировка")
@allure.title("Сортировка товаров по цене")
def test_sort_by_price(browser, sort_value, reverse):
    """Шесть исходных цен отображаются в выбранном порядке."""
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)
    prices = inventory_page.get_product_prices()
    assert len(prices) == 6
    inventory_page.sort(sort_value)

    assert inventory_page.get_product_prices() == sorted(prices, reverse=reverse)


@allure.feature("Корзина")
@allure.story("Добавление товара")
@allure.title("Добавление товара увеличивает счетчик корзины")
def test_add_product_to_cart(browser):
    """Добавление товара увеличивает счетчик и помещает выбранный товар в корзину."""
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)

    inventory_page.add_product("Sauce Labs Backpack")

    assert inventory_page.get_cart_count() == 1
    assert inventory_page.open_cart().get_product_names() == ["Sauce Labs Backpack"]


@allure.feature("Корзина")
@allure.story("Удаление товара")
@allure.title("Удаление товара уменьшает счетчик корзины")
def test_remove_product_from_inventory(browser):
    """Удаление добавленного товара обнуляет счетчик и очищает корзину."""
    inventory_page = LoginPage(browser).load().login(STANDARD_USER)

    inventory_page.add_product("Sauce Labs Backpack")
    inventory_page.remove_product("Sauce Labs Backpack")

    assert inventory_page.get_cart_count() == 0
    assert inventory_page.open_cart().get_product_names() == []
