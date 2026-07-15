"""
Improved RequestLoan page object with validations, explicit waits and helper methods.

This file provides a more robust interface for tests to interact with the
request loan page. It centralizes timeouts, returns result text for assertions,
and performs simple input validation so tests can be more explicit about
expected outcomes.
"""
from typing import Optional


class RequestLoanAI:
    """Page object for the Parabank request loan page with improved reliability.

    Usage:
        rl = RequestLoanAI(page)
        rl.open()
        result_text = rl.request_loan("50000", "1000")
        assert "Loan Request Processed" in result_text
    """

    def __init__(self, page, timeout: int = 10000, base_url: Optional[str] = None):
        self.page = page
        self.timeout = timeout
        self.base_url = base_url or "https://parabank.parasoft.com/parabank"

        # locators
        self.loan_amount = page.locator("#amount")
        self.down_payment = page.locator("#downPayment")
        self.apply_now_button = page.get_by_role("button", name="Apply Now")
        self.result_panel = page.locator("#rightPanel")

    def open(self):
        """Navigate to the request loan page."""
        self.page.goto(f"{self.base_url}/requestloan.htm")

    def request_loan(self, loan_amount, down_payment) -> str:
        """Submit the loan request and return the resulting panel text.

        The method performs basic validation on the input and waits for
        elements to be visible before interacting with them to reduce flakiness.
        It returns the text content of the right panel so tests can assert
        on success or error messages.
        """
        # Basic validation: ensure values are provided (empty string is allowed
        # to let the application show its own validation message)
        if loan_amount is None or down_payment is None:
            raise ValueError("loan_amount and down_payment must be provided (can be empty strings)")

        loan_str = str(loan_amount)
        down_str = str(down_payment)

        # Fill fields with explicit waits
        self.loan_amount.wait_for(state="visible", timeout=self.timeout)
        self.loan_amount.fill(loan_str)

        self.down_payment.wait_for(state="visible", timeout=self.timeout)
        self.down_payment.fill(down_str)

        # Click apply and wait for the result area to update
        self.apply_now_button.wait_for(state="visible", timeout=self.timeout)
        self.apply_now_button.click()

        # Wait for the right panel to contain some text indicating result
        self.result_panel.wait_for(state="visible", timeout=self.timeout)
        # Return the panel text so tests can make flexible assertions
        text = self.result_panel.inner_text()
        return text

    def get_result_text(self) -> str:
        """Return current right-panel text (may be empty)."""
        return self.result_panel.text_content() or ""


