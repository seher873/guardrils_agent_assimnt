import asyncio
from agents import Runner, set_tracing_disabled, InputGuardrailTripwireTriggered, OutputGuardrailTripwireTriggered
from my_agent.my_assistant import hotel_assistant

# Disable tracing if you don’t want logs
set_tracing_disabled(True)

async def main():
    try:
        res = await Runner.run(
            starting_agent=hotel_assistant,
            input="What is the total number of rooms in Hotel sareena?",
            context=None  # agar tum context nahi bhejna chahte ho
        )
        print("Assistant response:", res.final_output)

    except InputGuardrailTripwireTriggered as e:
        print(f"🚨 Tripwire triggered on input:\n{e}")

    except OutputGuardrailTripwireTriggered as e:
        print(f"🚨 Tripwire triggered on output:\n{e}")


if __name__ == "__main__":
    asyncio.run(main())
