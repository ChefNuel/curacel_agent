# main_agent.py
"""
This script ties everything together: fetching a Jira ticket, using the AI to
create a test plan, executing the plan with Playwright, and finally posting
the result back to the Jira ticket. This is the only file that needs to be run.
"""
import asyncio
# Import the specific functions needed from our other modules
from jira_connector import get_ticket_details, post_comment_to_jira
from agent_brain import analyze_ticket_with_llm
from agent_hands import execute_ui_test_with_playwright


async def main():
    # --- Step 1: Define the target Jira ticket to be tested ---
    target_ticket_id = "CLAIM-5671" 
    print(f"--- Fetching Live Ticket Details for {target_ticket_id} ---")
    
    ticket_text = get_ticket_details(target_ticket_id)

    if not ticket_text:
        print("Could not fetch ticket details. Exiting.")
        return

    # --- Step 2: Let the AI create the plan based on the ticket's description ---
    ai_plan = analyze_ticket_with_llm(ticket_text)
    
    # Initialize a default test result in case the AI fails
    test_result = "Test Failed: AI could not generate a valid plan."

    if ai_plan:
        # --- Step 3: Execute the UI test and capture the result ---
        test_result = await execute_ui_test_with_playwright(ai_plan)

    print(f"\n--- Final Test Result: {test_result} ---")

    # --- Step 4: Post the result back to the Jira ticket ---
    comment = f"🤖 Automated UI Test Result: {test_result}"
    post_comment_to_jira(target_ticket_id, comment)


if __name__ == "__main__":
    asyncio.run(main())