
import allure

from selenium.webdriver.common.by import By

from config import DEFAULT_TIMEOUT, SAUCEDEMO_URL
from models.value_objects import CheckoutData
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    URL = SAUCEDEMO_URL + "checkout-step-one.html"
    LOAD_MARKER = (By.ID, "checkout_info_container")

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        super().__init__(driver, timeout)

    @allure.step("Заполнить данные покупателя")
    def fill_information(self, data: CheckoutData):
        self.fill(self.FIRST_NAME, data.first_name)
        self.fill(self.LAST_NAME, data.last_name)
        self.fill(self.POSTAL_CODE, data.postal_code)
        return self

    @allure.step("Нажать Continue")
    def submit(self):
        self.click(self.CONTINUE_BUTTON)
        return self

    @allure.step("Продолжить оформление заказа")
    def continue_to_overview(self):
        self.submit()
        return CheckoutOverviewPage(
            self.driver, self.timeout
        ).wait_until_loaded()

    def get_error_message(self):
        return self.find(self.ERROR).text


class CheckoutOverviewPage(BasePage):
    URL = SAUCEDEMO_URL + "checkout-step-two.html"
    LOAD_MARKER = (By.ID, "checkout_summary_container")

    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    FINISH_BUTTON = (By.ID, "finish")

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        super().__init__(driver, timeout)

    def get_product_names(self):
        return [element.text for element in self.find_all(self.PRODUCT_NAME)]

    def get_product_prices(self):
        return [element.text for element in self.find_all(self.PRODUCT_PRICE)]

    @allure.step("Завершить оформление заказа")
    def finish(self):
        self.click(self.FINISH_BUTTON)
        return CheckoutCompletePage(
            self.driver, self.timeout
        ).wait_until_loaded()


class CheckoutCompletePage(BasePage):
    URL = SAUCEDEMO_URL + "checkout-complete.html"
    LOAD_MARKER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")
    BACK_TO_PRODUCTS = (By.ID, "back-to-products")

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        super().__init__(driver, timeout)

    def get_confirmation_message(self):
        return self.find(self.COMPLETE_HEADER).text

    @allure.step("Вернуться к товарам")
    def back_to_products(self):
        from pages.inventory_page import InventoryPage

        self.click(self.BACK_TO_PRODUCTS)
        return InventoryPage(self.driver, self.timeout).wait_until_loaded()
