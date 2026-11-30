
import allure

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from config import DEFAULT_TIMEOUT, SAUCEDEMO_URL
from models.value_objects import UserCredentials
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    URL = SAUCEDEMO_URL
    LOAD_MARKER = (By.ID, "login-button")

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        super().__init__(driver, timeout)

    @allure.step("Ввести данные пользователя")
    def enter_credentials(self, credentials):
        if not isinstance(credentials, UserCredentials):
            raise TypeError("Ожидается UserCredentials")

        self.fill(self.USERNAME, credentials.username)
        self.fill(self.PASSWORD, credentials.password)
        return self

    @allure.step("Нажать кнопку Login")
    def submit(self):
        self.click(self.LOGIN_BUTTON)
        return self

    @allure.step("Авторизоваться")
    def login(self, credentials, password=None):
        if password is not None:
            credentials = UserCredentials(credentials, password)

        self.enter_credentials(credentials)
        self.submit()

        WebDriverWait(self.driver, self.timeout).until(
            lambda driver: driver.current_url.endswith("/inventory.html")
            or bool(driver.find_elements(*self.ERROR))
        )

        if self.driver.current_url.endswith("/inventory.html"):
            return InventoryPage(self.driver, self.timeout).wait_until_loaded()

        return self

    def get_error_message(self):
        return self.find(self.ERROR).text
