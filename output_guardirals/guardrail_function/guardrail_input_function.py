from agents import RunContextWrapper, InputGuardrail, Agent, Runner, TResponseInputItem
from my_agent.guardrail import guardrail_agent   # spelling sahi
from agents.guardrail import GuardrailFunctionOutput  # output class

@InputGuardrail
async def guardrail_input_function(
    ctx: RunContextWrapper[None],
    agent: Agent,
    input: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    
    # Run guardrail agent
    res = await Runner.run(
        starting_agent=guardrail_agent,   # spelling fix (guardrial ❌ -> guardrail ✅)
        input=input,
        context=ctx.context
    )

    # Debug log
    print(f"Running guardrail for agent: {agent.name}")

    # Return guardrail output
    return GuardrailFunctionOutput(
        output_info=res.final_output,
        tripwire_triggered=not getattr(res.final_output, "is_hotel_sannata_query", False)
    )
