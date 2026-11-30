
import allure

from config import CHECKOUT_DATA, STANDARD_USER
from steps.sauce_demo_steps import SauceDemoSteps


@allure.feature("Step Layer")
@allure.title("Бизнес-шаги выполняют оформление заказа")
def test_checkout_with_step_layer(browser):
    """Бизнес-шаги ведут от авторизации до подтверждения завершенного заказа."""
    steps = SauceDemoSteps(browser)

    inventory_page = steps.login(STANDARD_USER)
    cart_page = inventory_page.add_product("Sauce Labs Backpack").open_cart()
    overview_page = steps.checkout(cart_page, CHECKOUT_DATA)

    assert overview_page.get_product_names() == ["Sauce Labs Backpack"]
    complete_page = overview_page.finish()
    assert complete_page.get_confirmation_message() == "Thank you for your order!"
    assert complete_page.back_to_products().is_loaded()
