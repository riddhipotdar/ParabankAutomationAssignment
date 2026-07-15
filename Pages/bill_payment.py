from playwright.async_api import Page


class BillPayment:
    """Page object for the Bill Payment page where the user can transfer X amount to other user"""
    def __init__(self, page):
        self.page = page
        #locators
        self.payee_name = page.locator("input[name='payee.name']")
        self.address = page.locator("input[name='payee.address.street']")
        self.city = page.locator("input[name='payee.address.city']")
        self.state = page.locator("input[name='payee.address.state']")
        self.zip = page.locator("input[name='payee.address.zipCode']")
        self.phone = page.locator("input[name='payee.phoneNumber']")
        self.account = page.locator("input[name='payee.accountNumber']")
        self.verify_account = page.locator("input[name='verifyAccount']")
        self.amount_to_transfer = page.locator("input[name='amount']")
        self.send_payment_button = page.get_by_role("button",name="Send Payment")

    def open(self):
        self.page.goto("https://parabank.parasoft.com/parabank/billpay.htm")

    def bill_payment_transaction(self, account_type):
        self.payee_name.fill(account_type["payee_name"])
        self.address.fill(account_type["address"])
        self.page.mouse.move(150, 250)
        self.page.wait_for_timeout(800)
        self.city.fill(account_type["city"])
        self.state.fill(account_type["state"])
        self.zip.fill(account_type["zip"])
        self.phone.fill(account_type["phone"])
        self.account.fill(account_type["account"])
        self.verify_account.fill(account_type["verify_account"])
        self.amount_to_transfer.fill(account_type["amount_to_transfer"])
        self.send_payment_button.click()
