import os
from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError as PlaywrightTimeout
from dotenv import load_dotenv

# Loading .env
load_dotenv()

def purchase(vendor_name, orders):
    with sync_playwright() as p:

        # Launch the browser
        browser = p.chromium.launch(channel="msedge",headless=False)
        page = browser.new_page()

        # Go to the eshopping page
        page.goto("https://kfs-prod.adminapps.cornell.edu/kfs/b2b.do?methodToCall=shopCatalogs")

        # Sign in to the page
        page.get_by_role("textbox").fill(os.getenv("CORNELL_USERNAME"))
        page.get_by_role("button", name="Continue").click()
        page.get_by_role("textbox").fill(os.getenv("CORNELL_PASSWORD"))
        page.get_by_role("button", name="Login").click()

        # Wait for Duo tap
        page.wait_for_url("https://kfs-prod.adminapps.cornell.edu/**", timeout=60000)

        page.wait_for_timeout(3000)

        # Look for the sciquest iframe
        frame = None
        for f in page.frames:
            if "sciquest.com" in f.url:
                frame = f
                break

        print("Found frame:", frame.url)

        # Look for vendor
        frame.locator("div.StickerCaption", has_text=vendor_name).click()

        # PUNCHING OUT
        frame.get_by_role("link", name="PunchOut", exact=True).click()
        page.wait_for_timeout(5000)

        # Look for the vendor iframe
        vendor_frame = None
        for f in page.frames:
            if f.url and "sciquest.com" not in f.url and "cornell.edu" not in f.url and f.url != "about:blank":
                vendor_frame = f
                break

        print("Vendor frame:", vendor_frame.url)

        # Choosing the vendor_automation_flow
        if vendor_name == "McMaster":
            _purchase_mcmaster(orders, vendor_frame)
        elif vendor_name == "DigiKey Corps":
            _purchase_digikey(orders, vendor_frame)
        elif vendor_name == "Amazon":
            _purchase_amazon(orders, vendor_frame)
        else:
            print("ERROR: Vendor not found")
            return 0


# Automation flow for McMaster
def _purchase_mcmaster(orders, vendor_frame):

    for order in orders:

        # Fill in the orders
        vendor_frame.fill("#parts_0__quantity", order["quantity"])
        vendor_frame.fill("#parts_0__partNumber", order["item"])
        vendor_frame.locator("#btnAddToCart").click()
        vendor_frame.wait_for_timeout(3000)

        # Look for a popup
        try:
            # Wait for the popup to appear, but only for 3 seconds
            vendor_frame.wait_for_selector("#dialog-suggestions", timeout=3000)
            # If it appears, handle it
            vendor_frame.locator("#primary-add").click()
        except PlaywrightTimeout:
            # If no popup, just move on
            pass

    # Finally submit the order
    vendor_frame.locator("#primaryButtonRight").click()



# Automation flow for DigiKey Corps
def _purchase_digikey(orders, vendor_frame):
    print("Still under progress")


# Automation flow for Amazon
def _purchase_amazon(orders, vendor_frame):
    print("Still under progress")

