
import allure

from pages.login_page import LoginPage


class SauceDemoSteps:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Авторизоваться в SauceDemo")
    def login(self, credentials):
        return LoginPage(self.driver).load().login(credentials)

    @allure.step("Перейти к оформлению заказа")
    def checkout(self, cart_page, checkout_data):
        return (
            cart_page.checkout()
            .fill_information(checkout_data)
            .continue_to_overview()
        )
