class RegistrationPage:
    """Page object for the Parabank New User Registration page"""

    def __init__(self, page):
        self.page = page

        # Locators
        self.first_name = page.locator("input[name='customer.firstName']")
        self.last_name = page.locator("input[name='customer.lastName']")
        self.address = page.locator("input[name='customer.address.street']")
        self.city = page.locator("input[name='customer.address.city']")
        self.state = page.locator("input[name='customer.address.state']")
        self.zip = page.locator("input[name='customer.address.zipCode']")
        self.phone = page.locator("input[name='customer.phoneNumber']")
        self.ssn = page.locator("input[name='customer.ssn']")
        self.username = page.locator("input[name='customer.username']")
        self.password = page.locator("input[name='customer.password']")
        self.confirm_password = page.locator("input[name='repeatedPassword']")
        self.register_button = page.get_by_role("button", name="Register")

    def open(self):
        self.page.goto("https://parabank.parasoft.com/parabank/register.htm",wait_until="domcontentloaded")
        self.page.mouse.move(200,300)
        self.page.wait_for_timeout(800)


    def fill_registration_form(self, user):
        self.first_name.fill(user["first_name"])
        self.last_name.fill(user["last_name"])
        self.page.mouse.move(150, 250)
        self.page.wait_for_timeout(800)
        self.address.fill(user["address"])
        self.city.fill(user["city"])
        self.state.fill(user["state"])
        self.zip.fill(user["zip"])
        self.page.mouse.move(650, 750)
        self.page.wait_for_timeout(600)
        self.phone.fill(user["phone"])
        self.ssn.fill(user["ssn"])
        self.page.mouse.move(150, 620)
        self.page.wait_for_timeout(600)
        self.username.fill(user["username"])
        self.password.fill(user["password"])
        self.confirm_password.fill(user["password"])

    def submit(self):
        self.register_button.click()
