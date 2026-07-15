from playwright.sync_api import expect

from Pages.base_page import BasePage
from Pages.login_page import LoginPage
from Pages.registration_page import RegistrationPage
from utils.test_data import valid_user, duplicate_user, missing_field_user, incorrect_username



def test_incorrectusername(page):
    login = LoginPage(page)
    login.open()
    login.login("wrongusername", "Password123")
    expect(page.get_by_text("The username and password could not be verified.")).to_be_visible()

def test_incorrectpassword(page):
    login = LoginPage(page)
    login.open()
    login.login("riddhi_user_2", "wrong")
    expect(page.get_by_text("The username and password could not be verified.")).to_be_visible()

def test_blankcredentials(page):
    login = LoginPage(page)
    login.open()
    login.login("", "")
    expect(page.get_by_text("Please enter a username and password.")).to_be_visible()

def test_validlogin(page):
    login = LoginPage(page)
    login.open()
    login.login("riddhi_user_2", "Password123")
    expect(page.get_by_text("Riddhi Potdar")).to_be_visible()

