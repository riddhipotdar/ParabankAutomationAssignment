from datetime import time


class AccountsPage:
    """Page object for Account page from where user can create a new account of Savings or Current type"""
    def __init__(self, page):
        self.page=page
        #locators
        self.account_link = page.get_by_role("link", name="Open New Account")
        self.account_type = page.locator("select#type")
        self.open_new_account_button = page.locator("input[value='Open New Account']")

    def open(self):
        self.page.goto("https://parabank.parasoft.com/parabank/openaccount.htm")

    def open_account(self, account_type):
        self.account_type.select_option(account_type)
        self.open_new_account_button.click()




