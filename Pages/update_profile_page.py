from Pages.base_page import BasePage


class UpdateProfilePage:
    """Page Object for the Parabank Update Profile page"""
    def __init__(self, page):
        self.page = page
        self.address = page.locator("input[name='customer.address.street']")
        self.city = page.locator("input[name='customer.address.city']")
        self.update_profile_button = page.get_by_role("button", name="Update Profile")

    def open(self):
        self.page.goto("https://parabank.parasoft.com/parabank/updateprofile.htm")

    def update_profile(self, address,city):
        self.address.fill(address)
        self.city.fill(city)
        self.update_profile_button.click()