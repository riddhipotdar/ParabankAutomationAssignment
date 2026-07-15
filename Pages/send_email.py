
class SendEmail:
    def __init__(self, page):
        self.page = page

    # Locators
        self.name = page.locator("input[name='name']")
        self.email = page.locator("input[name='email']")
        self.phone = page.locator("input[name='phone']")
        self.message = page.locator("textarea[name='message']")
        # Use an explicit button name to avoid matching multiple buttons on the page
        self.sendbutton = page.get_by_role("button", name="Send to Customer Care")


    def open(self):
        self.page.goto("https://parabank.parasoft.com/parabank/contact.htm")

    def send_email(self, name, email, phone, message):
        # Basic input fill with waits
        self.name.wait_for(state="visible")
        self.name.fill(name)

        self.email.wait_for(state="visible")
        self.email.fill(email)

        self.phone.wait_for(state="visible")
        self.phone.fill(phone)

        self.message.wait_for(state="visible")
        self.message.fill(message)

        self.sendbutton.wait_for(state="visible")
        self.sendbutton.click()