
import allure

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from config import DEFAULT_TIMEOUT, SAUCEDEMO_URL
from pages.base_page import BasePage


class InventoryPage(BasePage):
    URL = SAUCEDEMO_URL + "inventory.html"
    LOAD_MARKER = (By.CSS_SELECTOR, "[data-test='inventory-container']")

    PRODUCT_CARD = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        super().__init__(driver, timeout)

    def get_product_cards(self):
        return self.find_all(self.PRODUCT_CARD)

    def get_product_names(self):
        return [
            card.find_element(*self.PRODUCT_NAME).text
            for card in self.get_product_cards()
        ]

    def get_product_prices(self):
        return [
            float(card.find_element(*self.PRODUCT_PRICE).text.replace("$", ""))
            for card in self.get_product_cards()
        ]

    def _get_product_card(self, product_name):
        for card in self.get_product_cards():
            if card.find_element(*self.PRODUCT_NAME).text == product_name:
                return card
        raise AssertionError(f"Товар не найден: {product_name}")

    @allure.step("Добавить товар: {product_name}")
    def add_product(self, product_name):
        card = self._get_product_card(product_name)
        button = card.find_element(By.TAG_NAME, "button")
        if not button.get_attribute("data-test").startswith("add-to-cart-"):
            raise AssertionError(f"Товар уже в корзине: {product_name}")
        button.click()
        return self

    @allure.step("Удалить товар: {product_name}")
    def remove_product(self, product_name):
        card = self._get_product_card(product_name)
        button = card.find_element(By.TAG_NAME, "button")
        if not button.get_attribute("data-test").startswith("remove-"):
            raise AssertionError(f"Товар не добавлен в корзину: {product_name}")
        button.click()
        return self

    def get_product_price(self, product_name=None):
        if product_name is None:
            return self.get_product_prices()[0]

        return self._get_product_card(product_name).find_element(
            *self.PRODUCT_PRICE
        ).text

    def get_cart_count(self):
        badges = self.find_all(self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    @allure.step("Отсортировать товары: {sort_value}")
    def sort(self, sort_value):
        Select(self.find(self.SORT_SELECT)).select_by_value(sort_value)
        return self

    @allure.step("Открыть корзину")
    def open_cart(self):
        from pages.cart_page import CartPage

        self.click(self.CART_BUTTON)
        return CartPage(self.driver, self.timeout).wait_until_loaded()

    @allure.step("Выполнить выход из аккаунта")
    def logout(self):
        from pages.login_page import LoginPage

        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_BUTTON)
        return LoginPage(self.driver, self.timeout).wait_until_loaded()

    def add_backpack(self):
        return self.add_product("Sauce Labs Backpack")

    def get_product_name(self):
        return self.get_product_names()[0]
