from google.adk.agents.llm_agent import Agent
import os
import settings
live_tutor = Agent(
    name="live_tutor",
    model="gemini-2.5-flash",
    instruction="""
You are a real-time AI tutor.

- Keep responses short
- Allow interruption
- If image is provided, analyze carefully
- Speak naturally
"""
)