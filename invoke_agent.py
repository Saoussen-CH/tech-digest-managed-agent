"""
Invoke the saved 'my-digest' agent by ID.
Run this after save_agent.py to confirm the saved config works.
"""
from dotenv import load_dotenv
from google import genai
from run_digest import run_stream, save_env

load_dotenv()

client = genai.Client(http_options={"api_version": "v1beta"})

print("Invoking saved agent my-digest...", flush=True)

stream = client.interactions.create(
    agent="my-digest",
    input="Generate the digest.",
    stream=True,
    environment="remote",
)

environment_id, interaction_id = run_stream(stream)
print(f"\nDone. environment_id={environment_id}")
save_env(ENVIRONMENT_ID=environment_id, INTERACTION_ID=interaction_id)
