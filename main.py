import rich
import asyncio
import os
from dotenv import load_dotenv
from pydantic import BaseModel
from agents import (
    AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig,
    Agent, Runner,
    input_guardrail, output_guardrail,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered, OutputGuardrailTripwireTriggered
)

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY is not set in .env file.")

external_client = AsyncOpenAI(
    api_key=openai_api_key,
    base_url="https://api.openai.com/v1/"
)

model = OpenAIChatCompletionsModel(
    model="gpt-4o-mini",
    openai_client=external_client,
)

config = RunConfig(
    model=model,
    model_provider=external_client,
)

class TicketBookingOutput(BaseModel):
    response: str
    isLimitExceeded: bool

ticket_guard_agent = Agent(
    name="Ticket Booking Guard",
    instructions="""
        You validate movie ticket booking requests.
        If user tries to book more than 10 tickets, block them.
    """,
    output_type=TicketBookingOutput
)

@input_guardrail
async def ticket_input_guardrail(ctx, agent, input):
    result = await Runner.run(ticket_guard_agent, input, run_config=config)
    rich.print(result.final_output)
    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.isLimitExceeded
    )

booking_agent = Agent(
    name="Movie Booking Agent",
    instructions="You help users book movie tickets.",
    input_guardrails=[ticket_input_guardrail]
)

class MessageOutput(BaseModel):
    response: str

class SimpleOutput(BaseModel):
    isTooComplex: bool

simplicity_guard_agent = Agent(
    name="Simplicity Guard",
    instructions="""
        You check if the response is too complex for a normal user. 
        If it's too technical/jargon-heavy, mark it as too complex.
    """,
    output_type=SimpleOutput
)

@output_guardrail
async def simplicity_guardrail(ctx, agent: Agent, output) -> GuardrailFunctionOutput:
    result = await Runner.run(simplicity_guard_agent, output.response, run_config=config)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.isTooComplex
    )

user_agent = Agent(
    name="User Agent",
    instructions="Answer in a simple and friendly way about booking movies.",
    output_type=MessageOutput,
    output_guardrails=[simplicity_guardrail]
)

async def main():
    print("\n🎬 Welcome to the Movie Booking Agent!")
    print("Type 'exit' anytime to quit.\n")

    while True:
        user_input = input("👉 Enter your booking request or question: ")
        if user_input.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        if "ticket" in user_input.lower():
            try:
                result = await Runner.run(booking_agent, user_input, run_config=config)
                print("✅ Booking Allowed:", result.final_output)
            except InputGuardrailTripwireTriggered:
                print("❌ Booking Blocked (too many tickets).")
        else:
            try:
                result = await Runner.run(user_agent, user_input, run_config=config)
                print("🎬 Response:", result.final_output)
            except OutputGuardrailTripwireTriggered:
                print("❌ Response blocked (too complex for user).")

if __name__ == "__main__":
    asyncio.run(main())
