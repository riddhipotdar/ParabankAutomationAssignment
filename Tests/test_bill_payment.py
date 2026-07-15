from asyncio import timeout

from playwright.sync_api import expect

from Pages.accounts_page import AccountsPage
from Pages.bill_payment import BillPayment
from utils.test_data import payee_user, invalid_payee_user


def test_bill_payment(logged_in_page):
    bill_pay = BillPayment(logged_in_page)
    bill_pay.open()
    bill_pay.bill_payment_transaction(payee_user)
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("Bill Payment Complete")

def test_bill_payment_invalid(logged_in_page):
    bill_pay = BillPayment(logged_in_page)
    bill_pay.open()
    bill_pay.bill_payment_transaction(invalid_payee_user)
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("Please enter a valid amount")



