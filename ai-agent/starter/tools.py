"""Tools: normal Python functions the AI is allowed to ask us to run."""
import ast
import operator
import random

INVENTORY: list[str] = []


def roll_dice(sides: int = 20) -> int:
    return random.randint(1, int(sides))


def calculate(expression: str) -> float:
    """Safely work out maths like '48291 * 7317' (no eval!)."""
    ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
           ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg}

    def walk(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            return ops[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
            return ops[type(node.op)](walk(node.operand))
        raise ValueError("only numbers and + - * / ** allowed")

    return walk(ast.parse(expression, mode="eval").body)


def skill_check(action: str) -> dict:
    """Decide if a risky action (attack, jump, sneak, escape...) succeeds. You MUST obey the result.

    Python decides, not the AI, so the AI can't cheat.
    """
    roll = random.randint(1, 20)
    return {"action": action, "roll": roll, "result": "SUCCESS" if roll >= 10 else "FAIL"}


def add_item(item: str) -> str:
    """Put an item in the player's inventory."""
    INVENTORY.append(item)
    return f"Added {item}. Inventory: {INVENTORY}"


def show_inventory() -> list[str]:
    """List what the player is carrying."""
    return INVENTORY


# TODO: write your own tool here, e.g. flip_coin(), or your grade predictor!
#       Then add it to TOOLS below with a good description.


# The "menu" we show the AI. It decides which tool to use ONLY from these descriptions.
def schema(name, description, params=None, required=None):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": params or {}, "required": required or []}}}


TOOLS = {
    "roll_dice": (roll_dice, schema("roll_dice", "Roll a dice. Use this for ANY random outcome.",
                                    {"sides": {"type": "integer", "description": "number of sides, e.g. 6 or 20"}})),
    "calculate": (calculate, schema("calculate", "Do exact arithmetic. Use this for ANY maths.",
                                    {"expression": {"type": "string", "description": "e.g. '48291 * 7317'"}},
                                    ["expression"])),
    "skill_check": (skill_check, schema("skill_check",
                                        "Decide if a risky action (attack, jump, sneak, escape...) succeeds. "
                                        "You MUST obey the result.",
                                        {"action": {"type": "string"}}, ["action"])),
    "add_item": (add_item, schema("add_item", "Put an item in the player's inventory.",
                                  {"item": {"type": "string"}}, ["item"])),
    "show_inventory": (show_inventory, schema("show_inventory", "List what the player is carrying.")),
}
