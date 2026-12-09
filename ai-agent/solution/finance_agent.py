"""💰 HACKATHON TRACK: Finny, a mini finance advisor, built with the OpenAI Agents SDK.
Run it with:  make finance

The golden rule of fintech AI: the AI talks, PYTHON does the money maths.
A language model guessing your savings is a bug. A tested Python function is a product.
"""
from agents import Agent, Runner, function_tool

from brain import MODEL, show_tool_calls

NAME = "Finny"
PERSONALITY = (
    "You are Finny, a friendly money coach for teenagers in Malaysia. Money is in Malaysian ringgit (RM). "
    "You MUST use your tools for every calculation and quote their numbers exactly; never do maths yourself. "
    "Explain results simply in 2-4 sentences, with one practical tip. "
    "Never recommend specific stocks, crypto coins or products. "
    "End important answers with: (This is education, not financial advice.)"
)


# ─── Tools: real Python money maths. The docstring is what the AI reads to decide when to use it. ───
def compound_interest(start_amount: float, yearly_rate_percent: float, years: int,
                      monthly_deposit: float = 0) -> dict:
    """Calculate how savings grow with interest over time, e.g. 'RM1000 at 4% for 10 years'.

    Args:
        start_amount: money saved at the start, in RM
        yearly_rate_percent: interest rate per year, e.g. 4 for 4%
        years: how many years to save for
        monthly_deposit: extra money added every month, in RM
    """
    r = yearly_rate_percent / 100 / 12
    months = int(years) * 12
    if r == 0:
        final = start_amount + monthly_deposit * months
    else:
        growth = (1 + r) ** months
        final = start_amount * growth + monthly_deposit * (growth - 1) / r
    deposited = start_amount + monthly_deposit * months
    return {"final_amount": round(final, 2), "total_deposited": round(deposited, 2),
            "interest_earned": round(final - deposited, 2)}


def savings_plan(goal: float, months: int, already_saved: float = 0) -> dict:
    """Work out how much to save per month to reach a money goal, e.g. a RM3000 laptop in 10 months.

    Args:
        goal: how much the thing costs, in RM
        months: how many months until you want it
        already_saved: money already saved, in RM
    """
    if months <= 0:
        raise ValueError("months must be more than 0")
    left = max(goal - already_saved, 0)
    return {"save_per_month": round(left / months, 2), "still_needed": round(left, 2)}


def budget_split(monthly_income: float) -> dict:
    """Split a monthly income or allowance with the 50/30/20 rule (needs / wants / savings).

    Args:
        monthly_income: money received each month, in RM
    """
    return {"needs": round(monthly_income * 0.5, 2), "wants": round(monthly_income * 0.3, 2),
            "savings": round(monthly_income * 0.2, 2)}


# ─── The agent: name + personality + tools. The SDK runs the agent loop for you. ───
finny = Agent(
    name=NAME,
    model=MODEL,
    instructions=PERSONALITY,
    tools=[function_tool(compound_interest), function_tool(savings_plan), function_tool(budget_split)],
)


def main():
    print(f"💰 {NAME} is online ({len(finny.tools)} tools). Type 'quit' to leave. Try:")
    print("   'I get RM400 allowance a month, how should I split it?'")
    print("   'I want a RM3500 laptop in 8 months and have RM500. How much per month?'")
    print("   'If I invest RM1000 at 5% for 10 years and add RM100 a month, what do I get?'\n")
    history = []                                   # memory (Power-up 2)
    while (text := input("You: ")).lower() != "quit":
        result = Runner.run_sync(finny, history + [{"role": "user", "content": text}])
        show_tool_calls(result, "🧮")              # the tools Finny used (Power-up 3)
        history = result.to_input_list()
        print(f"{NAME}:", result.final_output, "\n")


if __name__ == "__main__":
    main()
