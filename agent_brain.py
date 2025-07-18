# agent_brain.py

"""
This module contains the "brain" of the agent. 

It is responsible for taking text from a Jira ticket and using an LLM to
convert it into a structured, high-level test plan consisting of
pre-defined function calls.
"""
import os
import json
import openai
from dotenv import load_dotenv

load_dotenv(override=True)
# Set the OpenAI API key from the environment variables
openai.api_key = os.getenv("OPENAI_API_KEY")

def analyze_ticket_with_llm(ticket_text):
    """Asks the AI to create a high-level plan using available functions."""
    print("--- Analyzing ticket with LLM... ---")

    # This prompt defines the AI's role, its capabilities, and the expected output format.

    system_prompt = """
    You are a QA automation planner. Your task is to convert a user story into a
    JSON list of functions to call based on the user's request.
    Your response must be only the raw JSON object.

    Available Functions:
    - {"function": "login_to_portal"}
    - {"function": "compare_cve_to_llm", "claim_id": "example-id-123"}
    """

    try:
        # Send the request to the OpenAI ChatCompletion endpoint
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": ticket_text}
            ],
            temperature=0.1
        )
        response_content = response['choices'][0]['message']['content']
        print("--- AI analysis complete. ---")
        # Parse the JSON string into a Python dictionary
        return json.loads(response_content)
    except Exception as e:
        print(f"Error from OpenAI: {e}")
        return None