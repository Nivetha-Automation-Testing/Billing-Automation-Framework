import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.billing_page import BillingPage


def test_billing(setup):

    driver = setup
    wait = WebDriverWait(driver,30)

    driver.get("https://vetribill.pythonanywhere.com/")

    login = LoginPage(driver)

    login.enter_username("admin")
    login.enter_password("Admin@123456")
    login.click_login()

    wait.until(
        EC.url_contains("/dashboard/")
    )

    print("✅ Login Successful")

    billing = BillingPage(driver)

    billing.open_billing()

    print("✅ Billing Page Opened")

    billing.search_product("Rice")

    billing.select_product("Rice")

    print("✅ Rice Added Successfully")

    time.sleep(5)