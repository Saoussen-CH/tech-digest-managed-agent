"""
Send today's digest via Gmail using the Gmail MCP server.
Run this after run_digest.py (ENVIRONMENT_ID and INTERACTION_ID must be set in .env).
"""
import os
import subprocess
from dotenv import load_dotenv, set_key
from google import genai
from run_digest import BASE_AGENT, run_stream

load_dotenv()

environment_id = os.environ["ENVIRONMENT_ID"]
interaction_id = os.environ["INTERACTION_ID"]
recipient = os.environ["RECIPIENT_EMAIL"]

# TODO 1: get a short-lived GCP access token scoped to the Gmail API
# gmail_token = subprocess.check_output(
#     ["gcloud", "auth", "print-access-token"], text=True
# ).strip()
raise NotImplementedError("Fill in TODO 1 before running this file.")

client = genai.Client()

print("Sending digest via Gmail...", flush=True)

stream = client.interactions.create(
    agent=BASE_AGENT,
    input=(
        f"Email today's tech digest to {recipient}. "
        "Subject: 'Tech Digest – <today's date>'. "
        "Body: the full digest summary text. Attach /workspace/digest.pdf."
    ),
    environment=environment_id,
    previous_interaction_id=interaction_id,
    stream=True,
    # TODO 2: add the tools list with the Gmail MCP server:
    # tools=[
    #     {"type": "code_execution"},
    #     {"type": "google_search"},
    #     {"type": "url_context"},
    #     {
    #         "type": "mcp_server",
    #         "name": "gmail",
    #         "url": "https://gmail.googleapis.com/mcp",
    #         "headers": {"Authorization": f"Bearer {gmail_token}"},
    #     },
    # ],
)

_, interaction_id = run_stream(stream)
set_key(".env", "INTERACTION_ID", interaction_id)
print("\nDigest sent.")
