from playwright.sync_api import expect

class HealthPage:
    def __init__(self, page):
        self.page = page
        self.search_input = "input[placeholder='Search']"
        self.row_selector = "tr"
        self.detail_status_selector = "div.w-24.h-6 div.bg-accentLight"  # green/gray status pill

    def open(self):
        self.page.click("text=Health")
        self.page.wait_for_load_state("networkidle")

    def search_camera(self, name: str):
        self.page.fill(self.search_input, name)
        self.page.wait_for_timeout(500)

    def get_status_from_details(self) -> str:
        """Read the status text from the right-hand detail pane"""
        status_element = self.page.locator(self.detail_status_selector)
        expect(status_element).to_be_visible(timeout=10000)
        return status_element.inner_text().strip().lower()

    def is_camera_online(self, name: str) -> bool:
        # Select row first (so details pane refreshes)
        row = self.page.locator(self.row_selector).filter(has_text=name).first
        row.click()
        self.page.wait_for_timeout(1000)

        # Get status from details pane
        status_text = self.get_status_from_details()
        print(f"DEBUG - Camera {name} status text: {status_text}")
        return "online" in status_text
