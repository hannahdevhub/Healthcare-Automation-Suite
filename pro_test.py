import asyncio
from playwright.async_api import async_playwright

async def run_pro_test():
    async with async_playwright() as p:
        # 1. Open a "Headed" browser (so you can see it work!)
        print("🚀 Launching Browser...")
        browser = await p.chromium.launch(headless=False, slow_mo=1000) # slow_mo lets you watch it
        page = await browser.new_page()

        # 2. Go to a Healthcare-related demo site
        print("🏥 Navigating to Patient Portal...")
        await page.goto("https://the-internet.herokuapp.com/login")

        # 3. Take a screenshot (Proof of testing!)
        print("📸 Taking evidence screenshot...")
        await page.screenshot(path="healthcare_portal_proof.png")

        # 4. Close
        print("✅ Test Complete. Browser shutting down.")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run_pro_test())

import asyncio
from playwright.async_api import async_playwright

async def run_healthcare_login_test():
    async with async_playwright() as p:
        # Launch browser - slow_mo=2000 lets you see the typing!
        browser = await p.chromium.launch(headless=False, slow_mo=2000)
        page = await browser.new_page()

        print("🏥 Opening Patient Portal...")
        await page.goto("https://the-internet.herokuapp.com/login")

        # Type into the username and password boxes
        print("✍️ Typing credentials...")
        await page.fill("input#username", "tomsmith")
        await page.fill("input#password", "SuperSecretPassword!")

        # Click the Login button
        print("🖱️ Clicking Login...")
        await page.click("button[type='submit']")

        # Final check
        print("🏁 Test finished. Check the browser window!")
        await asyncio.sleep(3) # Keeps the window open for 3 seconds so you can see the result
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run_healthcare_login_test())

