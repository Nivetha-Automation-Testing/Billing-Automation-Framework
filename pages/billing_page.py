from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BillingPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def open_billing(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[@href='/billing/']")
            )
        ).click()

    def search_product(self, product):
        search = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "productSearchInput")
            )
        )
        search.clear()
        search.send_keys(product)

    def select_product(self, product):
        self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//p[normalize-space()='{product}']/ancestor::div[contains(@onclick,'addToCart')]"
                )
            )
        ).click()