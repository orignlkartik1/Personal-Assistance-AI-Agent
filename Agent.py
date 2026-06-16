from google.adk.agents import Agent

root_agent = Agent(
    name="SimpleAssistant",
    model="gemini-2.5-flash",
    instruction="You are a helpful assistant."
)