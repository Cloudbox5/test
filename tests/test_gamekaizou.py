from collections.abc import Callable, Sequence

import pytest

import game
import gamekaizou

InputFeeder = Callable[[Sequence[str]], None]


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(gamekaizou.time, "sleep", lambda _: None)


@pytest.fixture
def feed_input(monkeypatch: pytest.MonkeyPatch) -> InputFeeder:
    def feed(answers: Sequence[str]) -> None:
        remaining = list(answers)

        def fake_input(prompt: str = "") -> str:
            if not remaining:
                raise AssertionError("テスト用の入力が不足しています")
            return remaining.pop(0)

        monkeypatch.setattr("builtins.input", fake_input)

    return feed


def fix_computer_hand(monkeypatch: pytest.MonkeyPatch, hand: game.Hand) -> None:
    monkeypatch.setattr(game, "draw_hand", lambda rng=None: hand)


def test_play_round_returns_win(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["1"])

    assert gamekaizou.play_round(show_computer_hand=False) is game.Outcome.WIN

    output = capsys.readouterr().out
    assert "あなたの勝ちです。" in output
    assert "コンピュータの手は" not in output


def test_play_round_shows_computer_hand(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["1"])

    gamekaizou.play_round(show_computer_hand=True)

    assert "コンピュータの手は: チョキ" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("computer", "player_input", "expected", "message"),
    [
        (game.Hand.GU, "2", game.Outcome.LOSE, "あなたの負けです。"),
        (game.Hand.GU, "1", game.Outcome.DRAW, "あいこです。"),
    ],
)
def test_play_round_returns_lose_or_draw(
    computer: game.Hand,
    player_input: str,
    expected: game.Outcome,
    message: str,
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, computer)
    feed_input([player_input])

    assert gamekaizou.play_round(show_computer_hand=False) is expected
    assert message in capsys.readouterr().out


@pytest.mark.parametrize("answer", ["n", "N", " n "])
def test_play_round_exits_on_n(
    answer: str,
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.GU)
    feed_input([answer])

    assert gamekaizou.play_round(show_computer_hand=False) is None


def test_play_round_reprompts_after_invalid_input(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["invalid", "0", "1"])

    assert gamekaizou.play_round(show_computer_hand=False) is game.Outcome.WIN

    output = capsys.readouterr().out
    assert output.count(gamekaizou.INVALID_HAND_MESSAGE) == 2


@pytest.mark.parametrize(
    ("answer", "expected"),
    [("y", True), ("Y", True), ("n", False), ("N", False)],
)
def test_ask_yes_no(answer: str, expected: bool, feed_input: InputFeeder) -> None:
    feed_input([answer])

    assert gamekaizou.ask_yes_no("テスト") is expected


def test_ask_yes_no_reprompts_on_invalid_input(
    feed_input: InputFeeder,
    capsys: pytest.CaptureFixture[str],
) -> None:
    feed_input(["maybe", "y"])

    assert gamekaizou.ask_yes_no("テスト") is True

    assert "無効な入力です。yかnを入力してください。" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("answers", "expected"),
    [
        (["1", "y"], gamekaizou.GameMode.THREE_WINS),
        (["2", "y"], gamekaizou.GameMode.REPEAT_UNTIL_QUIT),
        (["3", "y"], gamekaizou.GameMode.SINGLE_PLAY),
        (["4", "y"], gamekaizou.GameMode.FIRST_TO_THREE),
    ],
)
def test_select_mode(
    answers: list[str],
    expected: gamekaizou.GameMode,
    feed_input: InputFeeder,
) -> None:
    feed_input(answers)

    assert gamekaizou.select_mode() is expected


def test_select_mode_reprompts_on_invalid_choice(
    feed_input: InputFeeder,
    capsys: pytest.CaptureFixture[str],
) -> None:
    feed_input(["abc", "5", "2", "y"])

    assert gamekaizou.select_mode() is gamekaizou.GameMode.REPEAT_UNTIL_QUIT

    output = capsys.readouterr().out
    assert output.count("無効な入力です。1から4の数字を入力してください。") == 2


def test_select_mode_restarts_when_cancelled(
    feed_input: InputFeeder,
    capsys: pytest.CaptureFixture[str],
) -> None:
    feed_input(["1", "n", "3", "y"])

    assert gamekaizou.select_mode() is gamekaizou.GameMode.SINGLE_PLAY
    assert "選択をキャンセルしました。" in capsys.readouterr().out


@pytest.mark.parametrize(("answer", "expected"), [("y", True), ("n", False)])
def test_select_show_computer_hand(
    answer: str,
    expected: bool,
    feed_input: InputFeeder,
) -> None:
    feed_input([answer])

    assert gamekaizou.select_show_computer_hand() is expected


def test_play_until_wins_clears_after_three_wins(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["1", "1", "1"])

    gamekaizou.play_until_wins(show_computer_hand=False)

    output = capsys.readouterr().out
    assert "現在の勝利数: 1。あと2回勝利でゲームクリアです。" in output
    assert "現在の勝利数: 2。あと1回勝利でゲームクリアです。" in output
    assert "おめでとうございます！ゲームクリアです。" in output


def test_play_until_wins_stops_on_exit(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["1", "n"])

    gamekaizou.play_until_wins(show_computer_hand=False)

    assert "ゲームを終了します。" in capsys.readouterr().out


def test_play_until_quit_repeats_while_yes(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["1", "Y", "1", "n"])

    gamekaizou.play_until_quit(show_computer_hand=False)

    output = capsys.readouterr().out
    assert output.count("あなたの勝ちです。") == 2
    assert "ゲームを終了します。" in output


def test_play_until_quit_exits_on_n(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["n"])

    gamekaizou.play_until_quit(show_computer_hand=False)

    assert "ゲームを終了します。" in capsys.readouterr().out


def test_play_once_ends_after_one_round(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["1"])

    gamekaizou.play_once(show_computer_hand=False)

    output = capsys.readouterr().out
    assert output.count("只今より、じゃんけんを開始します。") == 1
    assert "ゲームを終了します。" in output


def test_play_first_to_three_player_wins(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["1", "1", "1"])

    gamekaizou.play_first_to_three(show_computer_hand=False)

    output = capsys.readouterr().out
    assert "Round 3" in output
    assert "あなたの勝利ですね" in output
    assert "あなたは敗北者です。" not in output


def test_play_first_to_three_computer_wins(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.GU)
    feed_input(["2", "2", "2"])

    gamekaizou.play_first_to_three(show_computer_hand=False)

    output = capsys.readouterr().out
    assert "あなたは敗北者です。" in output
    assert "あなたの勝利ですね" not in output


def test_play_first_to_three_counts_draws_as_rounds(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.GU)
    feed_input(["1", "2", "2", "2"])

    gamekaizou.play_first_to_three(show_computer_hand=False)

    output = capsys.readouterr().out
    assert "Round 4" in output
    assert "あなたは敗北者です。" in output


def test_play_first_to_three_exits_on_n(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.GU)
    feed_input(["n"])

    gamekaizou.play_first_to_three(show_computer_hand=False)

    output = capsys.readouterr().out
    assert "Round 1" in output
    assert "ゲームを終了します。" in output


def test_play_first_to_three_invalid_input_does_not_advance_round(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["invalid", "1", "1", "1"])

    gamekaizou.play_first_to_three(show_computer_hand=False)

    output = capsys.readouterr().out
    assert output.count("Round ") == 3
    assert "Round 4" not in output


def test_play_first_to_three_shows_computer_hand(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["1", "1", "1"])

    gamekaizou.play_first_to_three(show_computer_hand=True)

    assert capsys.readouterr().out.count("コンピュータの手は: チョキ") == 3


def test_sleep_exit_prints_characters_in_order(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    sleeps: list[float] = []
    monkeypatch.setattr(gamekaizou.time, "sleep", sleeps.append)

    gamekaizou.sleep_exit()

    assert sleeps == [1, 1, 1, 1, 0.2]
    assert capsys.readouterr().out.splitlines() == ["そ", "れ", "と", "も"]


def test_main_dispatches_selected_mode(
    feed_input: InputFeeder,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    fix_computer_hand(monkeypatch, game.Hand.CHOKI)
    feed_input(["3", "y", "n", "1"])

    gamekaizou.main()

    output = capsys.readouterr().out
    assert "あなたの勝ちです。" in output
    assert "ゲームを終了します。" in output
