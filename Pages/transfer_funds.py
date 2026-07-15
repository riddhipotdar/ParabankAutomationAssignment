class TransferFunds:
    """ Page Object for the Parabank Trnasfer Amount page, where the user can transfer funds"""
    def __init__(self,page):
        self.page = page
        self.account_link = page.get_by_role("link", name="Transfer Funds")
        self.transfer_amount = page.locator("#amount")
        self.open_new_account_button = page.locator("input[value='Transfer']")

    def open(self):
        self.page.goto("https://parabank.parasoft.com/parabank/transfer.htm")

    def transfer_funds(self, transfer_amount):
        self.account_link.click()
        self.transfer_amount.fill(transfer_amount)
        self.open_new_account_button.click()


