"""Fire the trigger immediately without waiting for the next scheduled time."""
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(http_options={"api_version": "v1beta"})
client.triggers.run(trigger_id=os.environ["TRIGGER_ID"])
print("Fired.")
