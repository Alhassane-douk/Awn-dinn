from playwright.sync_api import sync_playwright, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    try:
        page.goto("http://127.0.0.1:5000")
        page.get_by_role("link", name="View Your Books").click()
        page.get_by_role("link", name="My First Book").click()
        page.get_by_role("link", name="(Edit)").first.click()

        # Try to close the API key popup
        try:
            # The close button is inside the dialog, which is an iframe
            # However, the popup is not in an iframe, it's a regular div.
            # Let's try to find it by its ARIA label.
            close_button = page.locator('button[aria-label="Close"]')
            if close_button.is_visible(timeout=5000): # wait up to 5s for the button
                close_button.click()
        except Exception as e:
            print(f"Could not close popup, maybe it did not appear: {e}")


        prompt_input = page.get_by_placeholder("Enter your idea or prompt here...")
        prompt_input.fill("Write a chapter about the future of space exploration.")
        page.get_by_role("button", name="Generate with AI").click()

        editor_frame = page.frame_locator('.tox-edit-area__iframe')

        expect(editor_frame.locator("body")).to_contain_text(
            "This is AI-generated content",
            timeout=30000
        )

        page.screenshot(path="jules-scratch/verification/verification.png")

    finally:
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
