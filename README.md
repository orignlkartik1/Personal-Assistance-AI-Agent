# Personal Assistance AI Agent

A simple Google ADK-based assistant project. The current agent is defined in
`Agent.py` and exposes a `root_agent` named `SimpleAssistant` that uses the
`gemini-2.5-flash` model with a general helpful-assistant instruction.

## Project Structure

```text
.
|-- Agent.py
|-- PROJECT_DOCUMENTATION.md
|-- pyproject.toml
`-- README.md
```

## Requirements

- Python 3.14 or newer, based on `pyproject.toml`
- Google ADK installed in your Python environment
- Google/Gemini credentials configured for the ADK runtime

If Google ADK is not installed yet, install it in your virtual environment:

```powershell
pip install google-adk
```

## Usage

Activate your virtual environment, then run the agent with the Google ADK CLI:

```powershell
adk run Agent.py
```

You can also use ADK development tooling if you prefer an interactive local
development workflow.

## Agent Overview

The agent is created in `Agent.py`:

```python
from google.adk.agents import Agent

root_agent = Agent(
    name="SimpleAssistant",
    model="gemini-2.5-flash",
    instruction="You are a helpful assistant."
)
```

The `root_agent` variable is the entry point that Google ADK discovers and runs.

## Documentation

More detailed project documentation is available in
[PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md).
