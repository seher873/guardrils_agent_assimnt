import os
from dotenv import load_dotenv
from agents.models.openai_provider import OpenAIChatCompletionsModel
from openai import AsyncOpenAI

# Load environment variables
load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_base_url = os.getenv("BASE_URL")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set in .env")
if not gemini_base_url:
    raise ValueError("BASE_URL is not set in .env")

# Create OpenAI-style client for Gemini
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url=gemini_base_url
)

# Model configuration
GEMINI_MODEL = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)
