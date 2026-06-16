# Project Documentation

## Overview

This project contains a minimal Google ADK agent. It is intended as a starter
assistant that can be expanded with richer instructions, tools, memory, or
multi-agent workflows.

The main file is `Agent.py`. It creates a single ADK `Agent` instance and
assigns it to `root_agent`, which is the conventional entry point used by ADK.

## Current Agent

```python
root_agent = Agent(
    name="SimpleAssistant",
    model="gemini-2.5-flash",
    instruction="You are a helpful assistant."
)
```

### Fields

- `name`: The agent identifier. The current value is `SimpleAssistant`.
- `model`: The Gemini model used by the agent. The current value is
  `gemini-2.5-flash`.
- `instruction`: The system-level behavior guidance for the assistant.

## Runtime Flow

1. Google ADK loads `Agent.py`.
2. ADK discovers the `root_agent` variable.
3. User input is sent to the configured Gemini model.
4. The model responds according to the agent instruction.

## Local Setup

Create and activate a virtual environment if one is not already available:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install Google ADK:

```powershell
pip install google-adk
```

Run the agent:

```powershell
adk run Agent.py
```

## Configuration Notes

The project currently keeps configuration directly in `Agent.py`. For a larger
project, consider moving repeated or environment-specific settings into
environment variables or a configuration module.

Common values you may later customize:

- Model name
- Agent instruction
- Tool registrations
- Sub-agent definitions
- Environment-specific credentials

## Extending The Agent

Possible next improvements include:

- Add domain-specific instructions for the assistant.
- Register tools that allow the agent to call project functions or external
  services.
- Add tests for custom tools or helper modules.
- Update `pyproject.toml` with explicit runtime dependencies.
- Split agent setup into a package if the project grows beyond one file.

## Maintenance Checklist

When changing the agent:

- Keep `root_agent` available for ADK discovery.
- Document new tools, required environment variables, and setup steps.
- Keep README usage instructions aligned with the actual run command.
- Avoid committing local virtual environment files.
