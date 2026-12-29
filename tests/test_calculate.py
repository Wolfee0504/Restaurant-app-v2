from orders import calculate_total
from menu import MENU


def test_calculate_total_for_empty_order():
    assert calculate_total({}) == 0

def test_calculate_total_for_one_item():
    order = {"pizza": 2}

    assert calculate_total(order) == MENU["pizza"] * 2


def test_calculate_total_for_multiple_items():
    order = {"pizza": 2, "hamburger": 1}

    expected_total = MENU["pizza"] * 2 + MENU["hamburger"]

    assert calculate_total(order) == expected_total

