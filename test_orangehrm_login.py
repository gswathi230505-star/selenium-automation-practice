"""
Test Suite: OrangeHRM Login Page
Website: https://opensource-demo.orangehrmlive.com
Author: Swathi G
Tools: Selenium WebDriver, Pytest, Page Object Model (POM)
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options


# ──────────────────────────────────────────────
# PAGE OBJECT MODEL (POM)
# ──────────────────────────────────────────────

class LoginPage:
    """Page Object for OrangeHRM Login Page"""

    # XPath Locators
    USERNAME_FIELD   = (By.XPATH, "//input[@name='username']")
    PASSWORD_FIELD   = (By.XPATH, "//input[@name='password']")
    LOGIN_BUTTON     = (By.XPATH, "//button[@type='submit']")
    ERROR_MESSAGE    = (By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]")
    DASHBOARD_HEADER = (By.XPATH, "//h6[text()='Dashboard']")
    FORGOT_PASSWORD  = (By.XPATH, "//p[text()='Forgot your password? ']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # Explicit Wait – 10 seconds

    def open(self):
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    def enter_username(self, username):
        field = self.wait.until(EC.visibility_of_element_located(self.USERNAME_FIELD))
        field.clear()
        field.send_keys(username)

    def enter_password(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_FIELD))
        field.clear()
        field.send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def get_error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text

    def is_dashboard_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.DASHBOARD_HEADER))
            return True
        except:
            return False

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()


# ──────────────────────────────────────────────
# PYTEST FIXTURES
# ──────────────────────────────────────────────

@pytest.fixture(scope="function")
def driver():
    """Setup Chrome WebDriver before each test, quit after"""
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless")  # Uncomment to run headless
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


# ──────────────────────────────────────────────
# TEST CASES
# ──────────────────────────────────────────────

class TestLoginFunctionality:
    """
    Test Suite: Login Page – OrangeHRM
    Total Test Cases: 6
    Test Type: Functional + Negative Testing
    """

    def test_TC001_valid_login(self, login_page):
        """
        TC001 – Valid Login with correct credentials
        Expected: User is redirected to Dashboard
        """
        login_page.login("Admin", "admin123")
        assert login_page.is_dashboard_visible(), "Dashboard not visible after valid login"

    def test_TC002_invalid_username(self, login_page):
        """
        TC002 – Login with invalid username
        Expected: Error message displayed
        """
        login_page.login("wronguser", "admin123")
        error = login_page.get_error_message()
        assert "Invalid credentials" in error, f"Unexpected error: {error}"

    def test_TC003_invalid_password(self, login_page):
        """
        TC003 – Login with invalid password
        Expected: Error message displayed
        """
        login_page.login("Admin", "wrongpassword")
        error = login_page.get_error_message()
        assert "Invalid credentials" in error, f"Unexpected error: {error}"

    def test_TC004_empty_username(self, login_page):
        """
        TC004 – Login with empty username field
        Expected: Validation error shown
        """
        login_page.enter_password("admin123")
        login_page.click_login()
        error = login_page.get_error_message()
        assert error is not None, "No error shown for empty username"

    def test_TC005_empty_password(self, login_page):
        """
        TC005 – Login with empty password field
        Expected: Validation error shown
        """
        login_page.enter_username("Admin")
        login_page.click_login()
        error = login_page.get_error_message()
        assert error is not None, "No error shown for empty password"

    def test_TC006_both_fields_empty(self, login_page):
        """
        TC006 – Login with both fields empty
        Expected: Validation error shown
        """
        login_page.click_login()
        error = login_page.get_error_message()
        assert error is not None, "No error shown for empty credentials"
