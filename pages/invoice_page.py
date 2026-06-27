from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InvoicePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    invoice_menu = (By.XPATH, "//a[@href='/invoices/']")

    def open_invoice_page(self):
        self.wait.until(
            EC.element_to_be_clickable(self.invoice_menu)
        ).click()

        self.wait.until(
            EC.url_contains("/invoices/")
        )