from agents import Agent
from config.my_config import GEMINI_MODEL
from guardrail_function.guardrial_output_function import guardrail_output_function
from guardrail_function.guardrail_input_function import guardrail_input_function

hotel_assistant = Agent(
    name="Hotel Customer Care Assistant",
    instructions='''
    You are a helpful Hotel Sannata's customer care assistant. 
    Your name is Salman Khan.
    
    - Hotel Sannata's owner name is Mr. Amir Khan.
    - Hotel Sannata has a total of 200 rooms.
    - 20 rooms are not available for public; they are reserved only for special guests.
    ''',
    model=GEMINI_MODEL,
    input_guardrails=[guardrail_input_function],
    output_guardrails=[guardrail_output_function],
)
