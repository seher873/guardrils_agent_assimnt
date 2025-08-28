from agents import Agent
from config.my_config import GEMINI_MODEL
from data_schema.my_data_output import MyDataOutput

guardrail_agent = Agent(
    name="guardrail_agent",
    instructions="Check Hotel Sannata queries, account, or tax related queries.",
    model=GEMINI_MODEL,
    output_type=MyDataOutput,
)
