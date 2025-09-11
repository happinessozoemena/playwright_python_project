import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://cloudtwo-prod.vxgdemo.cloud-vms.com/"
USER = "demo7_test@vxg.io"
PASSWORD = "123456"

@pytest.mark.usefixtures("page")
def test_dahua_ptz_online(page: Page):
    # Step 1: Go to login page
    page.goto(BASE_URL)

    # Step 2: Enter email and password
    email_input = page.get_by_role("textbox", name="Email")
    password_input = page.get_by_role("textbox", name="Password")

    expect(email_input).to_be_visible()
    email_input.fill(USER)

    expect(password_input).to_be_visible()
    password_input.fill(PASSWORD)

    # Step 3: Click Sign In
    page.get_by_role("button", name="Sign In").click()

    # Step 4: Navigate to Health page
    page.get_by_role("button", name="Health").click()

    # Step 5: Search for Dahua-PTZ
    search_box = page.get_by_role("textbox", name="Search")
    expect(search_box).to_be_visible()
    search_box.fill("Dahua-PTZ")
    search_box.press("Enter")

    # Step 6: Assert Dahua-PTZ is online
    camera_row = page.get_by_role("paragraph").filter(has_text="Dahua-PTZ")
    expect(camera_row).to_be_visible()

    # Look for the status element (Online/Offline)
    status = page.locator("div", has_text="Online").first

    try:
        expect(status).to_be_visible(timeout=10000)
        print("✅ Dahua-PTZ camera is ONLINE as expected.")
    except Exception:
        page.screenshot(path="debug_failed_camera.png")
        text_content = camera_row.inner_text() if camera_row else "Row not found"
        raise AssertionError(
            f"❌ Dahua-PTZ should be online but appears offline.\n"
            f"Captured content: {text_content}. "
            f"Screenshot saved as debug_failed_camera.png"
        )
    

         
    # Click the "Alerts" button
    page.get_by_role("button", name="Alerts").click()

    # Click the dropdown (Alert rule: All)
    page.get_by_text("Alert rule: All").click()

    # Select the option
    
    page.get_by_role("option", name="Is there any security concern?").click()

    # ✅ Optional: Add assertion to confirm selection worked
    expect(page.get_by_text("Is there any security concern")).to_be_visible()
