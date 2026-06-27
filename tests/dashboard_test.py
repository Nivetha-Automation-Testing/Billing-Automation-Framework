import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage


def test_dashboard(setup):

    driver = setup
    driver.get("https://vetribill.pythonanywhere.com/")

    login = LoginPage(driver)

    login.enter_username("admin")
    login.enter_password("Admin@123456")
    login.click_login()

    WebDriverWait(driver,20).until(
        EC.visibility_of_element_located(
            (By.XPATH,"//h2[normalize-space()='Dashboard']")
        )
    )

    assert "dashboard" in driver.current_url.lower()

    print("✅ Dashboard Loaded Successfully")