import database
import importlib
from datetime import datetime



def test_save_get_list_and_delete_order(tmp_path, monkeypatch, capsys):
    test_db = tmp_path / "test_restaurant.db"
    monkeypatch.setattr(database, "DATABASE_PATH", test_db)

    database.initialize_database()

    order = {"pizza": 2, "hamburger": 1}
    order_id = database.save_order(order)

    assert order_id is not None

    saved_order = database.get_order(order_id)
    assert saved_order is not None
    assert saved_order["id"] == order_id
    assert saved_order["total"] == (
        database.MENU["pizza"] * 2 + database.MENU["hamburger"]
    )

    database.list_orders()
    output = capsys.readouterr().out

    assert f"#{order_id} |" in output
    assert saved_order["created_at"] in output
    assert f"Végösszeg: {saved_order['total']} Ft" in output

    assert database.delete_order(order_id) is True
    assert database.get_order(order_id) is None
    database.list_orders()
    output = capsys.readouterr().out
    assert "Még nincs elmentett rendelés." in output

def test_database_uses_path_from_environment(tmp_path, monkeypatch):

    test_db = tmp_path / "custom_restaurant.db"
    monkeypatch.setenv("RESTAURANT_DB_PATH", str(test_db))

    importlib.reload(database)
    database.initialize_database()

    assert database.DATABASE_PATH == test_db
    assert test_db.exists()


def test_add_items_to_existing_order(tmp_path, monkeypatch):
    test_db = tmp_path / "test_restaurant.db"
    monkeypatch.setattr(database, "DATABASE_PATH", test_db)

    database.initialize_database()

    order_id = database.save_order({"pizza": 2})
    assert order_id is not None

    result = database.add_items_to_order(
        order_id,
        {"pizza": 3, "hamburger": 1},
    )

    assert result is True

    updated_order = database.get_order(order_id)
    assert updated_order is not None

    items_by_name = {
        item["item_name"]: item
        for item in updated_order["items"]
    }

    assert items_by_name["pizza"]["quantity"] == 5
    assert items_by_name["hamburger"]["quantity"] == 1

def test_add_items_to_order_rejects_invalid_input(
    tmp_path, monkeypatch
):
    test_db = tmp_path / "test_restaurant.db"
    monkeypatch.setattr(database, "DATABASE_PATH", test_db)

    database.initialize_database()
    order_id = database.save_order({"pizza": 2})
    assert order_id is not None

    invalid_inputs = [
        {},
        {"unknown food": 1},
        {"pizza": 0},
        {"pizza": -1},
    ]

    for new_items in invalid_inputs:
        assert database.add_items_to_order(order_id, new_items) is False

    assert database.add_items_to_order(
        order_id + 999, {"pizza": 1}
    ) is False

    saved_order = database.get_order(order_id)
    assert saved_order is not None
    assert len(saved_order["items"]) == 1
    assert saved_order["items"][0]["item_name"] == "pizza"
    assert saved_order["items"][0]["quantity"] == 2
