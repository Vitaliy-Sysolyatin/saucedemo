
from dataclasses import dataclass


@dataclass(frozen=True)
class UserCredentials:
    username: str
    password: str


@dataclass(frozen=True)
class CheckoutData:
    first_name: str
    last_name: str
    postal_code: str
