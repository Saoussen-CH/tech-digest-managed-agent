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

client = genai.Client()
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
trigger = client.triggers.create(
    schedule="18 21 * * *",
    time_zone="UTC",
    display_name="daily-tech-digest",
    max_consecutive_failures=3,
    execution_timeout_seconds=600,
    interaction={
        "agent": "my-digest",
        "input": (
            f"Generate the daily tech digest following AGENTS.md instructions. "
            f"Then send an email to {recipient}:\n"
            "- Subject: Tech Digest - <today's date in YYYY-MM-DD format>\n"
            "- Body: the content of /workspace/summaries.json formatted as a readable "
            "newsletter (NOT raw JSON).\n"
            "- Attachment: /workspace/digest.pdf\n\n"
            "For Gmail auth: read /workspace/.gmail_creds.json, POST to "
            "https://oauth2.googleapis.com/token with grant_type=refresh_token "
            "and the client_id, client_secret, refresh_token from the file to get an "
            "access_token. Then POST to "
            "https://gmail.googleapis.com/gmail/v1/users/me/messages/send "
            "with Authorization: Bearer <access_token>."
        ),
        "environment": {
            "type": "remote",
            "sources": [
                {
                    "type": "inline",
                    "target": "/workspace/.gmail_creds.json",
                    "content": gmail_creds,
                }
            ],
        },
    },
)

save_env(TRIGGER_ID=trigger.id)
print(f"Trigger created: {trigger.id}")
print(f"Next run:        {trigger.next_run_time}")
