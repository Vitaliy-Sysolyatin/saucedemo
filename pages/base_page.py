
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    URL = None
    LOAD_MARKER = None

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout

    def open(self, url=None):
        target_url = url or self.URL
        if target_url is None:
            raise ValueError("Для страницы не задан URL")
        self.driver.get(target_url)
        return self

    def load(self):
        self.open()
        return self.wait_until_loaded()

    def is_loaded(self):
        if self.LOAD_MARKER is None:
            return True
        return bool(EC.visibility_of_element_located(self.LOAD_MARKER)(self.driver))

    def wait_until_loaded(self):
        WebDriverWait(self.driver, self.timeout).until(
            lambda driver: self.is_loaded()
        )
        return self

    def find(self, locator):
        return self.driver.find_element(*locator)

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        WebDriverWait(self.driver, self.timeout).until(
            EC.element_to_be_clickable(locator)
        ).click()
        return self

    def fill(self, locator, value):
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(value)
        return self
