from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    add_product_btn = (By.XPATH, "//button[contains(.,'Add Product')]")
    product_name = (By.NAME, "name")
    category = (By.ID, "categorySelect")
    cost_price = (By.NAME, "cost_price")
    selling_price = (By.NAME, "price")
    stock = (By.NAME, "initial_stock")
    submit_btn = (By.XPATH, "//button[@type='submit' and contains(.,'Add Product')]")

    # Methods
    def click_add_product(self):
        self.driver.find_element(*self.add_product_btn).click()

    def enter_product_name(self, name):
        self.driver.find_element(*self.product_name).send_keys(name)

    def select_category(self, value):
        Select(self.driver.find_element(*self.category)).select_by_visible_text(value)

    def enter_cost_price(self, price):
        self.driver.find_element(*self.cost_price).send_keys(price)

    def enter_selling_price(self, price):
        self.driver.find_element(*self.selling_price).send_keys(price)

    def enter_stock(self, qty):
        self.driver.find_element(*self.stock).send_keys(qty)

    def click_submit(self):
        self.driver.find_element(*self.submit_btn).click()