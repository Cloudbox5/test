import game


def test_janken_game_returns_success_for_win(monkeypatch, capsys):
    monkeypatch.setattr(game.joshu, "choice", lambda _: ("チョキ", 2))
    monkeypatch.setattr(game.time, "sleep", lambda _: None)
    monkeypatch.setattr("builtins.input", lambda _: "1")

    assert game.janken_game() == 1
    assert "あなたの勝ちです。" in capsys.readouterr().out


def test_janken_game_returns_exit_code_for_n(monkeypatch):
    monkeypatch.setattr(game.joshu, "choice", lambda _: ("グー", 1))
    monkeypatch.setattr("builtins.input", lambda _: "n")

    assert game.janken_game() == 9


def test_janken_game_rejects_non_numeric_input(monkeypatch, capsys):
    monkeypatch.setattr(game.joshu, "choice", lambda _: ("グー", 1))
    monkeypatch.setattr("builtins.input", lambda _: "invalid")

    assert game.janken_game() is None
    assert "無効な入力です。" in capsys.readouterr().out
