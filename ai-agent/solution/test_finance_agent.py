"""🧪 Money maths must be EXACT, so it's perfect for tests.  make test"""
import pytest

from finance_agent import finny, budget_split, compound_interest, savings_plan


def test_no_interest_just_adds_up():
    assert compound_interest(1000, 0, 5, monthly_deposit=100)["final_amount"] == 7000


def test_rm1000_at_5_percent_for_10_years():
    # Check with a calculator: 1000 * (1 + 0.05/12) ** 120
    assert compound_interest(1000, 5, 10)["final_amount"] == pytest.approx(1647.01, abs=0.01)


def test_interest_is_never_negative_for_positive_rates():
    assert compound_interest(500, 3, 2, monthly_deposit=50)["interest_earned"] > 0


def test_every_tool_has_a_description():
    # The AI picks tools ONLY from their docstrings, so a missing one is a bug.
    for tool in finny.tools:
        assert len(tool.description) > 10, f"{tool.name} needs a docstring"


# ✏️ TODO: when you've written savings_plan and budget_split, test them here.
#   e.g. budget_split(1000) should give needs 500, wants 300, savings 200
#   e.g. savings_plan(3000, 10) should give 300 per month
#   What about savings_plan(3000, 0)?


def test_budget_split():
    assert budget_split(1000) == {"needs": 500, "wants": 300, "savings": 200}


def test_savings_plan():
    assert savings_plan(3000, 10)["save_per_month"] == 300
    assert savings_plan(3000, 10, already_saved=3500)["still_needed"] == 0


def test_savings_plan_zero_months_is_an_error():
    with pytest.raises(ValueError):
        savings_plan(3000, 0)
