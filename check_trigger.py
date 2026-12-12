"""
Inspect a trigger: list recent executions and print output from the last run.
Run this after create_trigger.py has fired at least once.
"""
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

trigger_id = os.environ["TRIGGER_ID"]
client = genai.Client(http_options={"api_version": "v1beta"})

result = client.triggers.list_executions(trigger_id=trigger_id)
for ex in result.trigger_executions:
    print(f"{ex.status}  {ex.start_time}")
    if ex.interaction_id:
        interaction = client.interactions.get(ex.interaction_id)
        print(interaction.output_text[:200])
