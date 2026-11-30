
from models.value_objects import CheckoutData, UserCredentials


SAUCEDEMO_URL = "https://www.saucedemo.com/"

STANDARD_USER = UserCredentials(
    username="standard_user",
    password="secret_sauce",
)

LOCKED_OUT_USER = UserCredentials(
    username="locked_out_user",
    password="secret_sauce",
)

CHECKOUT_DATA = CheckoutData(
    first_name="Test",
    last_name="User",
    postal_code="12345",
)

DEFAULT_TIMEOUT = 10
