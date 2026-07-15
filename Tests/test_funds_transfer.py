from playwright.sync_api import expect

from Pages.transfer_funds import TransferFunds


def test_transfer_valid_funds(logged_in_page):
    funds = TransferFunds(logged_in_page)
    funds.open()
    funds.transfer_funds("20")
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("Transfer Complete!")

def test_transfer_invalid_funds(logged_in_page):
    funds = TransferFunds(logged_in_page)
    funds.open()
    funds.transfer_funds("errorfunds")
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("An internal error has occurred and has been logged.")
