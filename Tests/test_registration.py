import time

from playwright.sync_api import expect

from Pages.base_page import BasePage
from Pages.login_page import LoginPage
from Pages.registration_page import RegistrationPage
from utils.test_data import valid_user, duplicate_user, missing_field_user, incorrect_username


#Valid Registration test case
def test_newuserregistration(page):
             reg = RegistrationPage(page)
             reg.open()
             reg.fill_registration_form(valid_user)
             reg.submit()
             expect(page.get_by_text("Your account was created successfully")).to_be_visible()

def test_duplicateusername(page):
    reg = RegistrationPage(page)
    reg.open()
    reg.fill_registration_form(duplicate_user)
    reg.submit()
    expect(page.get_by_text("This username already exists")).to_be_visible()

def test_missingfieldsregistration(page):
    reg = RegistrationPage(page)
    reg.open()
    reg.fill_registration_form(missing_field_user)
    reg.submit()
    expect(page.get_by_text("City is required.")).to_be_visible()
    expect(page.get_by_text("Password is required.")).to_be_visible()
    expect(page.get_by_text("Password confirmation is required.")).to_be_visible()






