from orders import take_order


def test_take_order_returns_empty_dict_when_user_finishes_immediately(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "")

    assert take_order() == {}

def test_take_order_adds_one_item(monkeypatch):
    answers=iter(["pizza", "3", ""])                       
    monkeypatch.setattr("builtins.input", lambda prompt :next(answers))

    assert take_order() == {"pizza": 3}


def test_take_order_combines_repeated_items(monkeypatch):
    answers = iter(["pizza", "1", "pizza", "2", ""])

    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert take_order() == {"pizza": 3}

def test_take_order_ignores_unknown_item(monkeypatch, capsys):
    answers=iter(["spagetti", ""])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert take_order()=={}

    output=capsys.readouterr().out
    assert "nem szerepel az étlapon" in output

def test_take_order_retries_after_invalid_quantity(monkeypatch, capsys):
    answers=iter(["pizza", "kettő", "hamburger", "3", ""])

    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert take_order()=={"hamburger": 3}

    output=capsys.readouterr().out
    assert "egész számot adj meg" in output


