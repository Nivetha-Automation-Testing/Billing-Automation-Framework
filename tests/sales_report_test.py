from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.sales_report_page import SalesReportPage


def test_sales_report(setup):

    driver = setup
    wait = WebDriverWait(driver, 30)

    driver.get("https://vetribill.pythonanywhere.com/")

    login = LoginPage(driver)
    login.enter_username("admin")
    login.enter_password("Admin@123456")
    login.click_login()

    wait.until(EC.url_contains("/dashboard/"))

    print("✅ Login Successful")

    sales = SalesReportPage(driver)
    sales.open_sales_report()

    wait.until(EC.url_contains("/reports/sales/"))

    print("✅ Sales Report Page Opened Successfully")