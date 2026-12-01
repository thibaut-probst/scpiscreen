import os
import sys
from playwright.sync_api import sync_playwright

URL = os.environ.get("STREAMLIT_APP_URL")
if not URL:
    print("Error: missing STREAMLIT_APP_URL variable.")
    sys.exit(1)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    print(f"Browsing to {URL}...")
    page.goto(URL, wait_until="networkidle", timeout=60000)

    wake_button = page.locator("button:has-text('Yes, get this app back up!')")
    if wake_button.count() > 0:
        print("Application on sleep, wake button pressed...")
        wake_button.first.click()
        page.wait_for_timeout(20000)
    else:
        print("Application already active.")
        page.wait_for_timeout(10000)

    print(f"Page title: {page.title()}")
    browser.close()