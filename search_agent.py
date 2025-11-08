from google.adk.agents import Agent
from google.adk.tools import google_search

root_agent = Agent(
   name="basic_search_agent",
   model="gemini-2.5-flash",
   description="Agent that answers questions using Google Search.",
   instruction="You are an expert researcher who provides factual answers.",
   tools=[google_search]
)
