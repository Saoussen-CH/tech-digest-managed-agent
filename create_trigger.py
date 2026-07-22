"""
Schedule the my-digest agent to run daily.
Run this once after save_agent.py. The agent fires automatically on the schedule.
"""
from dotenv import load_dotenv, set_key
from google import genai

load_dotenv()

client = genai.Client()

# TODO 1: call client.triggers.create() with:
# schedule="0 9 * * *"     (9am UTC every day — adjust to your timezone)
# time_zone="UTC"
# display_name="daily-tech-digest"
# interaction={
#     "agent": "my-digest",
#     "input": "",
#     "environment": "remote",
# }
raise NotImplementedError("Fill in TODO 1 before running this file.")

print(f"Trigger created: {trigger.id}")
print(f"Next run:        {trigger.next_run_time}")
