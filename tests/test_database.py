import database
import importlib
import database



def test_save_get_list_and_delete_order(tmp_path, monkeypatch):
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

    orders = database.list_orders()
    assert len(orders) == 1
    assert orders[0]["id"] == order_id

    assert database.delete_order(order_id) is True
    assert database.get_order(order_id) is None
    assert database.list_orders() == []

def test_database_uses_path_from_environment(tmp_path, monkeypatch):

    test_db = tmp_path / "custom_restaurant.db"
    monkeypatch.setenv("RESTAURANT_DB_PATH", str(test_db))

    importlib.reload(database)
    database.initialize_database()

    assert database.DATABASE_PATH == test_db
    assert test_db.exists()
