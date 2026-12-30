from calculator import calculate


def test_calculation():
    assert calculate("2 + 3 * 4") == 14


def test_dictionary():
    assert calculate("{'a': 1}") == {"a": 1}
