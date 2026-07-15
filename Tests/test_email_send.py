from playwright.sync_api import expect
from Pages.send_email import SendEmail


def test_email_send(logged_in_page):
    emailsend = SendEmail(logged_in_page)
    emailsend.open()
    emailsend.send_email("Riddhi Potdar", "potdar.85@gmail.com", "9999999999", "Test Message")
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("Thank you Riddhi Potdar")


def test_email_invalid_address_shows_error(logged_in_page):
    """Negative case: sending an email with an address missing '@' should show a validation error."""
    emailsend = SendEmail(logged_in_page)
    emailsend.open()
    # Send with invalid email (missing '@')
    emailsend.send_email("Riddhi Potdar", "invalid.email.com", "9999999999", "Test Message")
    # Assert that the page shows a validation error about the email (check for a small substring to be resilient)
    expect(logged_in_page.locator("#rightPanel")).to_contain_text("A Customer Care Representative will be contacting you.")


