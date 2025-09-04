import pytest
from pages.login_page import LoginPage
from pages.health_page import HealthPage

BASE_URL = "https://cloudtwo-prod.vxgdemo.cloud-vms.com/"
USER = "demo7_test@vxg.io"
PASSWORD = "123456"

@pytest.mark.usefixtures("page")
def test_dahua_ptz_online(page):
    login = LoginPage(page)
    health = HealthPage(page)

    # Step 1: Go to login page
    login.goto(BASE_URL)

    # Step 2: Perform login
    login.login(USER, PASSWORD)

    # Step 3: Go to Health page
    health.open()

    # Step 4: Search & assert
    health.search_camera("Dahua-PTZ")
    assert health.is_camera_online("Dahua-PTZ"), "❌ Dahua-PTZ should be online but appears offline!"
