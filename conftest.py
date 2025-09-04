import pytest
from playwright.sync_api import sync_playwright

# This fixture will create a browser/page for every test
@pytest.fixture(scope="function")
def page(request):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=200)  # set headless=True for faster runs
        context = browser.new_context(record_video_dir="videos/")  # video folder
        page = context.new_page()

        yield page  # hand over to test

        # ✅ Collect artifacts after test
        if request.node.rep_call.failed:
            # Save screenshot on failure
            page.screenshot(path=f"screenshots/{request.node.name}.png", full_page=True)

            # Save trace (interactive replay of steps)
            context.tracing.start(screenshots=True, snapshots=True, sources=True)
            context.tracing.stop(path=f"traces/{request.node.name}-trace.zip")

        context.close()
        browser.close()

# Hook: lets us check if test failed/success
def pytest_runtest_makereport(item, call):
    if "page" in item.fixturenames:
        if call.when == "call":
            item.rep_call = call
