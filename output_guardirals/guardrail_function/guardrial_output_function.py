from agents import GuardrailFunctionOutput, output_guardrail, Runner, RunContextWrapper, Agent, TResponseInputItem

@output_guardrail
async def guardrail_output_function(
    ctx: RunContextWrapper[None],
    agent: Agent,
    output: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    
    # Lazy import to break circular dependency
    from my_agent.guardrail import guardrail_agent  

    res = await Runner.run(
        starting_agent=guardrail_agent,
        input=output,
        context=ctx.context
    )

    print(f"Checking output with guardrail from agent: {agent.name}")

    is_tripwire = False
    if hasattr(res.final_output, "is_hotel_sannata_account_or_tex_query"):
        is_tripwire = res.final_output.is_hotel_sannata_account_or_tex_query

    return GuardrailFunctionOutput(
        output_info=res.final_output,
        tripwire_triggered=is_tripwire
    )
