from playwright.sync_api import expect

from Pages.accounts_page import AccountsPage



def test_open_new_checking_account(logged_in_page):
    account = AccountsPage(logged_in_page)
    account.open()
    expect(logged_in_page.get_by_text("What type of Account would you like to open?")).to_be_visible()
    account.open_account("CHECKING")
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("Account Opened!")

def test_open_new_savings_account(logged_in_page):
    account = AccountsPage(logged_in_page)
    account.open()
    expect(logged_in_page.get_by_text("What type of Account would you like to open?")).to_be_visible()
    account.open_account("SAVINGS")
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("Account Opened!")



