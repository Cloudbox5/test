import random

import pytest

import game


@pytest.mark.parametrize(
    ("player", "computer", "expected"),
    [
        (game.Hand.GU, game.Hand.CHOKI, game.Outcome.WIN),
        (game.Hand.CHOKI, game.Hand.PA, game.Outcome.WIN),
        (game.Hand.PA, game.Hand.GU, game.Outcome.WIN),
        (game.Hand.GU, game.Hand.PA, game.Outcome.LOSE),
        (game.Hand.CHOKI, game.Hand.GU, game.Outcome.LOSE),
        (game.Hand.PA, game.Hand.CHOKI, game.Outcome.LOSE),
        (game.Hand.GU, game.Hand.GU, game.Outcome.DRAW),
        (game.Hand.CHOKI, game.Hand.CHOKI, game.Outcome.DRAW),
        (game.Hand.PA, game.Hand.PA, game.Outcome.DRAW),
    ],
)
def test_judge(player: game.Hand, computer: game.Hand, expected: game.Outcome) -> None:
    assert game.judge(player, computer) is expected


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("1", game.Hand.GU),
        ("2", game.Hand.CHOKI),
        ("3", game.Hand.PA),
        (" 2 ", game.Hand.CHOKI),
    ],
)
def test_parse_hand_accepts_valid_input(raw: str, expected: game.Hand) -> None:
    assert game.parse_hand(raw) is expected


@pytest.mark.parametrize("raw", ["", "0", "4", "abc", "1.5", "gu"])
def test_parse_hand_rejects_invalid_input(raw: str) -> None:
    assert game.parse_hand(raw) is None


@pytest.mark.parametrize(
    ("hand", "expected"),
    [
        (game.Hand.GU, "グー"),
        (game.Hand.CHOKI, "チョキ"),
        (game.Hand.PA, "パー"),
    ],
)
def test_hand_label(hand: game.Hand, expected: str) -> None:
    assert hand.label == expected


def test_draw_hand_returns_hand() -> None:
    assert isinstance(game.draw_hand(), game.Hand)


def test_draw_hand_is_reproducible_with_seed() -> None:
    first = game.draw_hand(random.Random(42))
    second = game.draw_hand(random.Random(42))
    assert first is second


def test_draw_hand_works_without_rng() -> None:
    assert game.draw_hand() in game.Hand
