
import allure

from selenium.webdriver.common.by import By

from config import DEFAULT_TIMEOUT, SAUCEDEMO_URL
from pages.base_page import BasePage


class CartPage(BasePage):
    URL = SAUCEDEMO_URL + "cart.html"
    LOAD_MARKER = (By.CSS_SELECTOR, "[data-test='cart-list']")

    PRODUCT_CARD = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        super().__init__(driver, timeout)

    def get_product_names(self):
        return [
            card.find_element(*self.PRODUCT_NAME).text
            for card in self.find_all(self.PRODUCT_CARD)
        ]

    def get_product_prices(self):
        return [
            card.find_element(*self.PRODUCT_PRICE).text
            for card in self.find_all(self.PRODUCT_CARD)
        ]

    def get_product_name(self):
        return self.get_product_names()[0]

    def get_product_price(self, product_name=None):
        if product_name is None:
            return float(self.get_product_prices()[0].replace("$", ""))

        for card in self.find_all(self.PRODUCT_CARD):
            if card.find_element(*self.PRODUCT_NAME).text == product_name:
                return card.find_element(*self.PRODUCT_PRICE).text

        raise AssertionError(f"Товар не найден: {product_name}")

    @allure.step("Удалить товар из корзины: {product_name}")
    def remove_product(self, product_name):
        for card in self.find_all(self.PRODUCT_CARD):
            if card.find_element(*self.PRODUCT_NAME).text == product_name:
                card.find_element(By.TAG_NAME, "button").click()
                return self

        raise AssertionError(f"Товар не найден: {product_name}")

    @allure.step("Перейти к оформлению заказа")
    def checkout(self):
        from pages.checkout_page import CheckoutPage

        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver, self.timeout).wait_until_loaded()

    @allure.step("Вернуться к товарам")
    def continue_shopping(self):
        from pages.inventory_page import InventoryPage

        self.click(self.CONTINUE_SHOPPING_BUTTON)
        return InventoryPage(self.driver, self.timeout).wait_until_loaded()
