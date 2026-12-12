"""Pause or delete the scheduled trigger."""
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(http_options={"api_version": "v1beta"})

# pause (keeps the trigger; resume later with status="active")
client.triggers.update(id=os.environ["TRIGGER_ID"], status="paused")
print("Paused.")

# to delete permanently, replace the two lines above with:
# client.triggers.delete(id=os.environ["TRIGGER_ID"])
# print("Deleted.")
