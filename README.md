# Curacel AI QA Agent

This project is a proof-of-concept AI agent designed to automate the validation of Jira tickets by executing UI tests on a web application.

## 🚀 Overview

The agent performs the following end-to-end workflow:
1.  **Fetches a ticket** from a Jira project.
2.  Uses an **OpenAI LLM (GPT-4)** to analyze the ticket's acceptance criteria and generate a high-level test plan.
3.  **Executes the plan** using Playwright to perform automated UI actions, such as logging in and testing application features.
4.  **Posts the final test result** (Pass/Fail) back to the original Jira ticket as a comment.

## 🛠️ Tech Stack

* **Python**: Core programming language
* **Playwright**: For browser automation and UI testing
* **OpenAI API**: For the language model "brain"
* **Jira API**: For fetching tickets and posting feedback

## ⚙️ Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd health-qa-aiagent
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Install Playwright browsers:**
    ```bash
    playwright install
    ```

5.  **Create the `.env` file:**
    Create a `.env` file in the root directory and add the following credentials:
    ```env
    OPENAI_API_KEY="your_openai_api_key"
    JIRA_API_TOKEN="your_jira_api_token"
    JIRA_USERNAME="your_jira_email"
    JIRA_SERVER="[https://your-company.atlassian.net](https://your-company.atlassian.net)"
    PROVIDER_PORTAL_USERNAME="your_app_username"
    PROVIDER_PORTAL_PASSWORD="your_app_password"
    ```

## ▶️ How to Run

1.  Update the `target_ticket_id` variable in the `main_agent.py` file to the Jira ticket you want to test.
2.  Run the agent from the terminal:
    ```bash
    python main_agent.py
    ```