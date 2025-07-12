import asyncio
from playwright.async_api import async_playwright

async def main():
    """
    This script verifies the Playwright setup by launching a browser
    and navigating to the target URL.
    """
    async with async_playwright() as p:
        print("Launching browser...")
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        target_url = "http://dev.claims.curacel.co"
        print(f"Navigating to {target_url}...")

        try:
            await page.goto(target_url, timeout=60000)
            page_title = await page.title()
            print(f"Successfully reached page with title: '{page_title}'")
            print("\n✅ Verification Successful: Playwright is configured correctly.")

        except Exception as e:
            print(f"\n❌ Verification Failed: Could not navigate to the URL.")
            print(f"Error: {e}")

        finally:
            await browser.close()
            print("Browser closed.")

if __name__ == "__main__":
    asyncio.run(main())