"""
Send today's tech digest PDF to your inbox via the Gmail API.
Run this after run_digest.py (ENVIRONMENT_ID and INTERACTION_ID must be set in .env).

Prerequisites:
1. Enable the Gmail API in your GCP project.
2. Create an OAuth 2.0 client ID (Desktop app) and download credentials.json.
3. Add RECIPIENT_EMAIL to .env.
"""
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from run_digest import BASE_AGENT, run_stream, save_env

load_dotenv()

environment_id = os.environ["ENVIRONMENT_ID"]
interaction_id = os.environ["INTERACTION_ID"]
recipient = os.environ["RECIPIENT_EMAIL"]

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
]
TOKEN_FILE = Path(".gmail_token.json")

# TODO 1: load or refresh an OAuth 2.0 access token.
# - If TOKEN_FILE exists, load Credentials from it.
# - If creds are expired but have a refresh_token, call creds.refresh(Request()) and save.
# - Otherwise run InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
#   with flow.run_local_server(port=8080, open_browser=False) and save.
creds = None
if TOKEN_FILE.exists():
    creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN_FILE.write_text(creds.to_json())
    else:
        flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
        creds = flow.run_local_server(port=8080, open_browser=False)
        TOKEN_FILE.write_text(creds.to_json())

client = genai.Client()
print("Sending digest...", flush=True)

stream = client.interactions.create(
    agent=BASE_AGENT,
    # TODO 2: set input= to instruct the agent to send the email.
    # Tell it to: read /workspace/summaries.json and format it as a readable newsletter
    # (NOT raw JSON), attach /workspace/digest.pdf, and POST to the Gmail REST API
    # (https://gmail.googleapis.com/gmail/v1/users/me/messages/send) using creds.token
    # in the Authorization header.
    input=(
        "Use the Gmail REST API to send an email:\n"
        f"  To: {recipient}\n"
        "  Subject: Tech Digest - <today's date in YYYY-MM-DD format>\n"
        "  Attachment: /workspace/digest.pdf attached as digest.pdf\n\n"
        "For the body, read /workspace/summaries.json and format it as a "
        "human-readable newsletter, NOT raw JSON. Use this structure:\n"
        "  Tech Digest - <date>\n\n"
        "  === <source name> ===\n"
        "  1. <title>\n"
        "     <summary>\n\n"
        "Steps:\n"
        "1. Parse /workspace/summaries.json and build the formatted body text above.\n"
        "2. Read /workspace/digest.pdf as bytes.\n"
        "3. Build a MIME multipart message using Python's email library.\n"
        "4. Base64url-encode the raw message.\n"
        "5. POST to https://gmail.googleapis.com/gmail/v1/users/me/messages/send "
        "with Authorization header using this token: "
        f"{creds.token}"
    ),
    environment=environment_id,
    previous_interaction_id=interaction_id,
    stream=True,
)

_, interaction_id = run_stream(stream)
save_env(INTERACTION_ID=interaction_id)
print("\nEmail sent. Check your inbox.")
