from selenium.webdriver.common.by import By


class SalesReportPage:

    def __init__(self, driver):
        self.driver = driver

    sales_menu = (By.XPATH, "//a[@href='/reports/sales/']")

    def open_sales_report(self):
        self.driver.find_element(*self.sales_menu).click()