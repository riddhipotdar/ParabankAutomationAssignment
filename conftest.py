import os
import time

import pytest
from Pages.registration_page import RegistrationPage
from Pages.login_page import LoginPage
import random


@pytest.fixture()
def logged_in_page(page):
    """
        Provides a logged-in session reused across all tests.
        Avoids repeated login and CAPTCHA triggering.
        """
    username = "Riddhi_Test"+str(random.randint(100,200))
    password = "Password123"
    user = {
        "first_name": "Test",
        "last_name": "User",
        "address": "MG Road",
        "city": "Pune",
        "state": "MH",
        "zip": "411001",
        "phone": "9999999999",
        "ssn": "123456789",
        "username": username,
        "password": password
    }
    print("Username is - ",username)

    #Register a user
    reg = RegistrationPage(page)
    reg.open()
#    self.page.mouse.move(200, 300)
#   self.page.wait_for_timeout(800)
    reg.fill_registration_form(user)
#    self.page.mouse.move(300, 100)
#    self.page.wait_for_timeout(800)
    reg.submit()
# yield page
    # Current - BROKEN
    # yield page  <- COMMENTED OUT!

    # Should be:
    return page

    # Logout
    page.get_by_role("link", name="Log Out").click()

    # Login as the registered user
    login = LoginPage(page)
    login.open()
    login.login(username, password)

    return page



@pytest.fixture(scope="session")
def browser(playwright):
    headless = os.getenv("CI", "").lower() in {"1", "true", "yes"}
    browser = playwright.chromium.launch_persistent_context(
        headless=headless,
        user_data_dir="chrome-data",
        java_script_enabled=True,
        args=[
            "--disable-blink-features=AutomationControlled"
        ]
    )
    yield browser
    browser.close()

@pytest.fixture(scope="session")
def page(browser):
    page = browser.new_page()
    yield page
