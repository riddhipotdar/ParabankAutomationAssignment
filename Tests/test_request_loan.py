from playwright.sync_api import expect

from Pages.request_loan import RequestLoan


def test_apply_for_loan(logged_in_page):
        apply = RequestLoan(logged_in_page)
        apply.open()
        apply.request_loan("500000","10000")
        expect(logged_in_page.locator("#rightPanel")).to_contain_text("Loan Request Processed")
        expect(logged_in_page.locator("#rightPanel")).to_contain_text("You do not have sufficient funds for the given down payment.")


def test_request_loan_invalid_amount_shows_internal_error(logged_in_page):
    """Negative case: entering a non-numeric loan amount should show an internal error message."""
    rl = RequestLoan(logged_in_page)
    rl.open()
    rl.request_loan("abc", "1000")
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("An internal error has occurred and has been logged.")

