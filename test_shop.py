import pytest

from shop import label, load_rules, price

RULES = """
normal: amount
sale: amount * 0.9
large: amount - 5 if amount > 50 else amount
"""


def test_rules():
    assert list(load_rules(RULES)) == ["normal", "sale", "large"]


@pytest.mark.parametrize(
    ("name", "amount", "expected"),
    [("normal", 20, 20), ("sale", 100, 90), ("large", 80, 75), ("large", 30, 30)],
)
def test_price(name, amount, expected):
    assert price(load_rules(RULES)[name], amount) == pytest.approx(expected)


def test_label():
    assert label(1234567.5) == "1,234,567.50 EUR"
