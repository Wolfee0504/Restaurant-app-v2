

from main import display_menu, display_order_summary
from menu import MENU


def test_display_menu_shows_all_menu_items(capsys):
    display_menu()

    output = capsys.readouterr().out

    for item_name, price in MENU.items():
        assert f"{item_name}: {price} Ft" in output


def test_display_order_summary_shows_item_total_and_order_total(capsys):
    order = {"pizza": 2}
    total = MENU["pizza"] * 2

    display_order_summary(order, total)

    output = capsys.readouterr().out

    assert f"2 db pizza: {total} Ft" in output
    assert f"Végösszeg: {total} Ft" in output


def test_display_order_summary_shows_message_for_empty_order(capsys):
    display_order_summary({}, 0)

    output = capsys.readouterr().out

    assert "Nem rendeltél semmit." in output
