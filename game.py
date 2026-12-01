import random
from enum import Enum, IntEnum, auto


class Hand(IntEnum):
    GU = 1
    CHOKI = 2
    PA = 3

    @property
    def label(self) -> str:
        """画面表示用の日本語名を返す。"""
        return _HAND_LABELS[self]


_HAND_LABELS: dict[Hand, str] = {
    Hand.GU: "グー",
    Hand.CHOKI: "チョキ",
    Hand.PA: "パー",
}


class Outcome(Enum):
    WIN = auto()
    LOSE = auto()
    DRAW = auto()


def judge(player: Hand, computer: Hand) -> Outcome:
    """プレイヤーとコンピューターの手を比べて勝敗を返す。"""
    difference = (int(player) - int(computer)) % 3
    if difference == 0:
        return Outcome.DRAW
    if difference == 2:
        return Outcome.WIN
    return Outcome.LOSE


def parse_hand(raw: str) -> Hand | None:
    """ユーザー入力を Hand に変換する。無効な入力は None を返す。"""
    try:
        return Hand(int(raw.strip()))
    except ValueError:
        return None


def draw_hand(rng: random.Random | None = None) -> Hand:
    """コンピューターの手をランダムに選ぶ。"""
    if rng is None:
        return random.choice(list(Hand))
    return rng.choice(list(Hand))
