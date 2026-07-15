# ParaBank Automation Framework

## Overview
This project automates end-to-end user workflows of the ParaBank demo application
using Playwright with Python and Pytest.

## Features Automated
- User Registration
- User Login
- Open New Account
- Fund Transfer
- Bill Payment

## Tech Stack
- Playwright (Python)
- Pytest
- Page Object Model (POM)

## Framework Design
- Feature-wise test segregation
- Reusable Page Objects
- Session-based login using fixtures
- Robust locator strategy for legacy HTML
- HTML reporting and logging

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Run tests:
   pytest --html=reports/report.html --self-contained-html

## Notes
- CAPTCHA is avoided using session-scoped authentication
- Assertions are content-based due to legacy UI rendering

## CI/CD
- GitHub Actions runs the email Playwright tests on pushes, pull requests, and nightly.
- The workflow is defined in `.github/workflows/python-tests.yml`.
- To run locally with the same setup:
  - `pip install -r requirements.txt`
  - `playwright install --with-deps chromium`
  - `pytest Tests/test_email_send.py -v --html=reports/report.html --self-contained-html`
