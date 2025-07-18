"""
This module acts as a library of reusable UI actions.

Each function in this file represents a high-level user workflow that can be
executed by the agent's "hands" (agent_hands.py). This approach makes the
automation code modular and easier to maintain.
"""
import asyncio
from playwright.async_api import async_playwright, expect

async def login_to_portal(page, username, password):

    print("ACTION: Logging in...")
    
    # Go to the page and wait for the network to be idle, ensuring the page is fully loaded
    await page.goto("http://dev.claims.curacel.co", wait_until="networkidle")
    
    # Find the email field by its placeholder text and wait for it to be ready
    email_field = page.get_by_placeholder("Email Address")
    await email_field.wait_for(state="visible", timeout=15000)
    await email_field.fill(username)
    
    # Find the password field by its HTML type attribute
    password_field = page.locator('input[type="password"]')
    await password_field.wait_for(state="visible", timeout=5000)
    await password_field.fill(password)
    
    # Find the login button by its accessible role and visible name
    login_button = page.get_by_role("button", name="Login")
    await login_button.wait_for(state="visible", timeout=5000)
    await login_button.click()
    
    # Wait for the URL to change to the dashboard URL, confirming a successful login
    await page.wait_for_url("**/dashboard", timeout=20000)
    print("Login successful.")

async def compare_cve_to_llm(page, claim_id):
    # Navigates to the CVE comparison page and verifies the result.
    print(f"ACTION: Comparing CVE to LLM for claim ID {claim_id}...")
    
    await page.get_by_text("CVE", exact=True).click()
    await page.get_by_text("Compare CVE to LLM Results", exact=True).click()
    
    await page.get_by_placeholder("Separate with comma").fill(claim_id)
    await page.get_by_role("button", name="Compare Results").click()
    
    
    expected_ID = claim_id
    
    # Find the specific table row 'tr' that contains our claim_id
    result_row = page.locator(f"tr:has-text('{claim_id}')")
    

    diagnosis_cell = result_row.locator("td").nth(0)
    await diagnosis_cell.get_by_text(expected_ID).wait_for(state="visible")
    
    print(f"Verification successful: Row for Claim ID {claim_id} with diagnosis '{expected_ID}' is visible.")