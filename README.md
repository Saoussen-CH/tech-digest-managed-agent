# Build a Daily Tech Digest Agent with Managed Agents on the Gemini API

Codelab starter repo. Follow the codelab to build a managed agent that fetches live tech news, writes editorial summaries, generates a PDF, delivers it via Gmail, and runs on a daily schedule, powered by [Managed Agents on the Gemini API](https://ai.google.dev/gemini-api/docs/managed-agents).

**Codelab:** [https://codelabs.developers.google.com/tech-digest-managed-agent](https://codelabs.developers.google.com/tech-digest-managed-agent)

## What you build

An agent that runs in a Google-hosted Linux sandbox and:

1. Fetches today's headlines from Hacker News, TechCrunch, and The Verge
2. Writes sharp editorial summaries in a configured voice
3. Generates a formatted PDF and saves it to `/workspace/digest.pdf`
4. Delivers the digest to your inbox via the Gmail API
5. Runs automatically every day on a cron schedule

## Repo layout

```
run_digest.py        # Steps 1-3: first call, customize with voice + skill, add safety hook
download_pdf.py      # Step 4: download digest.pdf from the sandbox
refine_digest.py     # Step 5: multi-turn: ask the agent to refine the digest
save_agent.py        # Step 6: save your configured agent by ID
invoke_agent.py      # Step 6: invoke the saved agent
send_digest.py       # Step 7: deliver the digest via the Gmail API
create_trigger.py    # Step 8: schedule daily runs with triggers
check_trigger.py     # helper: check trigger status
fire_trigger.py      # helper: fire the trigger immediately
pause_trigger.py     # helper: pause or delete the trigger
delete_agent.py      # cleanup helper
.agents/
  AGENTS.md          # editorial voice loaded into every run
  skills/digest-pdf/
    SKILL.md         # PDF generation playbook
    scripts/generate_pdf.py
codelab/
  index.lab.md       # codelab source (claat markdown)
  generate.sh        # regenerate docs/ from index.lab.md
docs/                # generated HTML served by GitHub Pages
pyproject.toml
```

## Setup

```bash
# 1. Clone
git clone https://github.com/Saoussen-CH/tech-digest-managed-agent
cd tech-digest-managed-agent

# 2. Install dependencies (requires uv)
uv sync

# 3. Set your API key
cp .env.example .env
cloudshell edit .env   # or open .env in your editor
```

Get a Gemini API key at [aistudio.google.com](https://aistudio.google.com).

## Run

Follow the codelab steps in order. Each file has numbered TODOs to fill in.
