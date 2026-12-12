"""
Schedule the my-digest agent to run daily.
Run this once after save_agent.py and send_digest.py (requires .gmail_token.json).
The trigger generates the digest and emails it automatically each day.
"""
import json
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from run_digest import save_env

load_dotenv()

client = genai.Client(http_options={"api_version": "v1beta"})
recipient = os.environ["RECIPIENT_EMAIL"]

# Read OAuth credentials so the agent can get a fresh access token each run.
# The refresh token never expires (unlike the 1-hour access token).
creds_raw = json.loads(Path("credentials.json").read_text())
installed = creds_raw.get("installed") or creds_raw.get("web")
gmail_creds = json.dumps({
    "client_id": installed["client_id"],
    "client_secret": installed["client_secret"],
    "refresh_token": json.loads(Path(".gmail_token.json").read_text())["refresh_token"],
    "token_uri": "https://oauth2.googleapis.com/token",
})

# TODO 1: call client.triggers.create() with:
# schedule="5 15 * * *"         (15:05 UTC for testing; adjust to your preferred daily time)
# time_zone="UTC"
# display_name="daily-tech-digest"
# max_consecutive_failures=3    (optional)
# execution_timeout_seconds=600 (default)
# interaction={
#     "agent": "my-digest",
#     "input": "Generate the digest then send it to {recipient} via Gmail...",
#     "environment": {
#         "type": "remote",
#         "sources": [{"type": "inline", "target": "/workspace/.gmail_creds.json",
#                      "content": gmail_creds}],
#     },
# }
raise NotImplementedError("Fill in TODO 1 before running this file.")

save_env(TRIGGER_ID=trigger.id)
print(f"Trigger created: {trigger.id}")
print(f"Next run:        {trigger.next_run_time}")
