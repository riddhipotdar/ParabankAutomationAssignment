"""
Login page object for Parabank application.
Handles user authentication and logout operations.
"""
import os


class LoginPage:
    """Page object for the Parabank login page"""
    def __init__(self, page):
        self.page = page

        # locators
        self.username = page.locator("input[name='username']")
        self.password = page.locator("input[name='password']")
        self.login_button = page.get_by_role("button", name="Log In")

    def open(self):
        self.page.goto("https://parabank.parasoft.com/parabank/index.htm?ConnType=JDBC")


    def login(self, username, password):
        """
        Perform login action with provided credentials.
        
        Args:
            username (str): User's login username
            password (str): User's login password
        """
        # Wait for username field to be ready and fill with credentials
        self.username.wait_for(state="visible")
        self.username.fill(username)
        
        # Fill password field with provided password
        self.password.wait_for(state="visible")
        self.password.fill(password)
        
        # Click the login button to submit credentials
        self.login_button.wait_for(state="visible")
        self.login_button.click()

    def logout(self):
        logout_link = self.page.get_by_role("link", name="Log Out")
        logout_link.wait_for(state="visible", timeout=120)
        logout_link.click()
