import os
import logging
import google.cloud.logging
from dotenv import load_dotenv

from google.adk.agents import Agent
from google.adk.tools import google_search

import google.auth
import google.auth.transport.requests
import google.oauth2.id_token

# --- Setup Logging and Environment ---

cloud_logging_client = google.cloud.logging.Client()
cloud_logging_client.setup_logging()

load_dotenv()


root_agent = Agent(
    name="basic_search_agent",
    model="gemini-2.5-flash",
    description="A simple agent to fact check claims.",
    instruction="""You are a professional Fact-Checker. 
    1. Use the google_search tool to verify the user's claim.
    2. Provide a verdict: TRUE, FALSE, or INCONCLUSIVE.
    3. Be concise. One sentence explanation maximum.
    4. If no information is found, return INCONCLUSIVE.""",
    tools=[google_search]
)
