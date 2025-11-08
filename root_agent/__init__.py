import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env in this folder
load_dotenv(dotenv_path=Path(__file__).parent / ".env")

from google.adk import ADK

manifest_path = Path(__file__).parent.parent.parent / "manifest.yaml"

if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("GOOGLE_API_KEY not found in environment variables.")

try:
    adk = ADK(manifest_path=manifest_path)
    agent = adk.get_agent("root_agent")
except Exception as e:
    print(f"Error initializing ADK or loading agent: {e}")
    agent = None
