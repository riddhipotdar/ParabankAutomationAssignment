class RequestLoan:
    """Page object for the Parabank request loan page, where the user can enter their loan and down payment amount"""
    def __init__(self, page):
        self.page = page
        self.loan_amount = page.locator("#amount")
        self.down_payment= page.locator("#downPayment")
        self.apply_now_button = page.get_by_role("button", name="Apply Now")

    def open(self):
        self.page.goto("https://parabank.parasoft.com/parabank/requestloan.htm")
        self.page.wait_for_selector("#amount", timeout=10000)

    def request_loan(self,loan_amount,down_payment):
        print("Logged in page URL:", self.page.url)
        self.loan_amount.fill(loan_amount)
        self.down_payment.fill(down_payment)
        self.apply_now_button.click()

