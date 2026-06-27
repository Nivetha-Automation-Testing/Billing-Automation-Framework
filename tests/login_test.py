from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


def test_login(setup):

    driver = setup
    driver.get("https://vetribill.pythonanywhere.com/")

    login = LoginPage(driver)

    login.enter_username("admin")
    login.enter_password("Admin@123456")
    login.click_login()

    dashboard = DashboardPage(driver)

    assert dashboard.is_dashboard_displayed()

    print("Login Successful")