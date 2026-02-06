from playwright.sync_api import sync_playwright

def verify_landing_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            page.goto("http://localhost:3000")

            # Check title (Next.js default might be just local host or something if I didn't set metadata, but I am looking for content)

            # Check text
            page.wait_for_selector('text=VidIQ Clone')

            # Screenshot
            page.screenshot(path="frontend_verification.png")
            print("Screenshot saved to frontend_verification.png")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    verify_landing_page()
