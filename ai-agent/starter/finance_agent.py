"""💰 HACKATHON TRACK: Finny, a mini finance advisor.
Run it with:  make finance
Only change the parts marked ✏️. The compound_interest tool already works: try it first!

The golden rule of fintech AI: the AI talks, PYTHON does the money maths.
A language model guessing your savings is a bug. A tested Python function is a product.
"""
import json

from brain import think

NAME = "Finny"
PERSONALITY = (
    "You are Finny, a friendly money coach for teenagers in Malaysia. Money is in Malaysian ringgit (RM). "
    "You MUST use your tools for every calculation and quote their numbers exactly; never do maths yourself. "
    "Explain results simply in 2-4 sentences, with one practical tip. "
    "Never recommend specific stocks, crypto coins or products. "
    "End important answers with: (This is education, not financial advice.)"
)


# ─── Tools: real Python money maths ───
def compound_interest(start_amount: float, yearly_rate_percent: float, years: int,
                      monthly_deposit: float = 0) -> dict:
    """How much savings grow with interest, compounded monthly."""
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


# ✏️ TODO 1: savings_plan(goal, months, already_saved=0)
#    How much to save each month to reach a goal?  Return {"save_per_month": ..., "still_needed": ...}
#    What should happen if months is 0?

# ✏️ TODO 2: budget_split(monthly_income)
#    The 50/30/20 rule: 50% needs, 30% wants, 20% savings. Return a dict with all three.

# BONUS: a loan / "buy now pay later" calculator. How much does RM2000 at 18% a year really cost?


# ─── The menu: the AI picks tools ONLY from these descriptions ───
def tool(func, description, params=None, required=None):
    return func, {"type": "function", "function": {
        "name": func.__name__, "description": description,
        "parameters": {"type": "object", "properties": params or {}, "required": required or []}}}


NUM = {"type": "number"}
TOOLS = dict([
    ("compound_interest", tool(compound_interest,
        "Calculate how savings grow with interest over time (e.g. 'RM1000 at 4% for 10 years').",
        {"start_amount": NUM, "yearly_rate_percent": NUM, "years": {"type": "integer"}, "monthly_deposit": NUM},
        ["start_amount", "yearly_rate_percent", "years"])),
    # ✏️ TODO 3: add savings_plan and budget_split to the menu, with clear descriptions
])


# ─── The agent loop (same as Power-up 3) ───
def run_tools(calls):
    for call in calls:
        name, args = call["function"]["name"], call["function"]["arguments"]
        try:
            result = TOOLS[name][0](**args)
        except Exception as e:
            result = f"ERROR: {e}"
        print(f"   🧮 {name}({args}) -> {result}")
        messages.append({"role": "tool", "tool_name": name, "content": json.dumps(result)})


def main():
    messages.append({"role": "system", "content": PERSONALITY})
    menu = [schema for _, schema in TOOLS.values()]
    print(f"💰 {NAME} is online ({len(TOOLS)} tools). Try:")
    print("   'I get RM400 allowance a month, how should I split it?'")
    print("   'I want a RM3500 laptop in 8 months and have RM500. How much per month?'")
    print("   'If I invest RM1000 at 5% for 10 years and add RM100 a month, what do I get?'\n")
    while (text := input("You: ")).lower() != "quit":
        messages.append({"role": "user", "content": text})
        while True:
            reply = think(messages, tools=menu)
            messages.append(reply)
            if not reply.get("tool_calls"):
                break
            run_tools(reply["tool_calls"])
        print(f"{NAME}:", reply["content"], "\n")


messages: list[dict] = []

if __name__ == "__main__":
    main()
