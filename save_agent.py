from dotenv import load_dotenv
from google import genai
from run_digest import BASE_AGENT, AGENTS_MD, SKILL_MD, GENERATE_PDF_PY

load_dotenv()

client = genai.Client()

# Delete existing agent with this ID if it already exists (safe to re-run)
try:
    client.agents.delete(id="my-digest")
    print("Deleted existing my-digest agent.")
except Exception:
    pass

# TODO 1: fill in description= and base_environment= in the call below.
# base_environment type="remote", three inline sources:
# AGENTS_MD → .agents/AGENTS.md
# SKILL_MD  → .agents/skills/digest-pdf/SKILL.md
# GENERATE_PDF_PY → .agents/skills/digest-pdf/scripts/generate_pdf.py
agent = client.agents.create(
    id="my-digest",
    base_agent=BASE_AGENT,
    agent_config={
        "type": "antigravity",
        "model": "gemini-3.6-flash",
    },
    description="Daily tech digest with editorial voice and PDF generation.",
    base_environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": AGENTS_MD,
            },
            {
                "type": "inline",
                "target": ".agents/skills/digest-pdf/SKILL.md",
                "content": SKILL_MD,
            },
            {
                "type": "inline",
                "target": ".agents/skills/digest-pdf/scripts/generate_pdf.py",
                "content": GENERATE_PDF_PY,
            },
        ],
    },
)


print(f"Saved: {agent.id}")

for a in client.agents.list().agents or []:
    print(f"{a.id}: {getattr(a, 'description', '')}")
