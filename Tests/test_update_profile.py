from playwright.sync_api import expect

from Pages.accounts_page import AccountsPage
from Pages.update_profile_page import UpdateProfilePage


def test_profile_update(logged_in_page):
    update = UpdateProfilePage(logged_in_page)
    update.open()
    update.update_profile("SB road","Nagpur")
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("Profile Updated")
