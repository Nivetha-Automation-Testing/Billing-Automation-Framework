import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.login_page import LoginPage


def test_inventory(setup):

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

    # Open Inventory Page
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[@href='/inventory/']")
        )
    ).click()

    wait.until(
        EC.url_contains("/inventory/")
    )

    print("✅ Inventory Page Opened")

    # Click Add Product
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(.,'Add Product')]")
        )
    ).click()

    print("✅ Add Product Popup Opened")

    # Product Name
    wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "name")
        )
    ).send_keys("Soap001")

    # Category
    Select(
        driver.find_element(By.ID, "categorySelect")
    ).select_by_visible_text("Grocery")

    # Purchase Price
    driver.find_element(
        By.NAME,
        "cost_price"
    ).send_keys("100")

    # Selling Price
    driver.find_element(
        By.NAME,
        "price"
    ).send_keys("120")

    # Stock Quantity
    driver.find_element(
        By.NAME,
        "initial_stock"
    ).send_keys("20")

    # Click Add Product
    driver.find_element(
        By.XPATH,
        "//button[@type='submit' and contains(.,'Add Product')]"
    ).click()

    print("✅ Product Added Successfully")

    time.sleep(5)