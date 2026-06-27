from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.settings_page import SettingsPage


def test_settings(setup):

    driver = setup
    wait = WebDriverWait(driver,30)

    driver.get("https://vetribill.pythonanywhere.com/")

    login = LoginPage(driver)
    login.enter_username("admin")
    login.enter_password("Admin@123456")
    login.click_login()

    wait.until(EC.url_contains("/dashboard/"))

    print("✅ Login Successful")

    settings = SettingsPage(driver)
    settings.open_settings()

    wait.until(EC.url_contains("/settings/"))

    print("✅ Settings Page Opened Successfully")