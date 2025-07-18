"""
This module handles all communication with the Jira API.
It is responsible for fetching ticket details and posting comments back to a ticket.
"""
import os
from dotenv import load_dotenv
from jira import JIRA, JIRAError

load_dotenv(override=True)

JIRA_SERVER = os.getenv("JIRA_SERVER")
JIRA_USERNAME = os.getenv("JIRA_USERNAME")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")

def get_ticket_details(ticket_id):
    # Connects to Jira and fetches the description and acceptance criteria for a given ticket.

    print(f"Connecting to Jira server at {JIRA_SERVER}...")
    try:
        
        jira = JIRA(
            server=JIRA_SERVER,
            basic_auth=(JIRA_USERNAME, JIRA_API_TOKEN)
        )
        print("Jira connection successful.")
    except JIRAError as e:
        print(f"Failed to connect to Jira: {e.text}")
        return None

    try:
        print(f"Fetching details for ticket: {ticket_id}...")
        ticket = jira.issue(ticket_id)
        
        description = ticket.fields.description or "No description found."
        acceptance_criteria = getattr(ticket.fields, 'customfield_10017', "No acceptance criteria found.")
        
        combined_text = f"TICKET DESCRIPTION:\n{description}\n\nACCEPTANCE CRITERIA:\n{acceptance_criteria}"
        return combined_text
        
    except JIRAError as e:
        print(f"Error fetching ticket {ticket_id}: {e.text}")
        return None
    
def post_comment_to_jira(ticket_id, comment_text):
    # Posts a comment to a specific Jira ticket.
    print(f"--- Posting comment to {ticket_id} ---")
    try:
        jira = JIRA(server=JIRA_SERVER, basic_auth=(JIRA_USERNAME, JIRA_API_TOKEN))
        jira.add_comment(ticket_id, comment_text)
        print("Comment posted successfully.")
    except JIRAError as e:
        print(f"Failed to post comment: {e.text}")