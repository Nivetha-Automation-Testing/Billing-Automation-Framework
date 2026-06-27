from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.invoice_page import InvoicePage


def test_invoice(setup):

    driver = setup
    wait = WebDriverWait(driver, 30)

    # Open Application
    driver.get("https://vetribill.pythonanywhere.com/")

    # Login
    login = LoginPage(driver)
    login.enter_username("admin")
    login.enter_password("Admin@123456")
    login.click_login()

    # Wait for Dashboard
    wait.until(
        EC.url_contains("/dashboard/")
    )

    print("✅ Login Successful")

    # Open Invoice Page
    invoice = InvoicePage(driver)
    invoice.open_invoice_page()

    print("✅ Invoice Page Opened Successfully")