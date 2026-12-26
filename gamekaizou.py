import time
from collections.abc import Callable
from enum import IntEnum

import game


class GameMode(IntEnum):
    THREE_WINS = 1
    REPEAT_UNTIL_QUIT = 2
    SINGLE_PLAY = 3
    FIRST_TO_THREE = 4


TARGET_WINS = 3
EXIT_CHARACTERS = "それとも"
EXIT_CHARACTER_DELAY_SECONDS = 1.0
EXIT_PAUSE_SECONDS = 0.2

MODE_MENU = """じゃんけんモードを選択してください:
1: 勝利数3回で終了
2: Nを入力するまで繰り返す
3: 1回だけプレイ
4: コンピュータかプレイヤーが3勝するまで繰り返す"""

OUTCOME_MESSAGES: dict[game.Outcome, str] = {
    game.Outcome.WIN: "あなたの勝ちです。",
    game.Outcome.LOSE: "あなたの負けです。",
    game.Outcome.DRAW: "あいこです。",
}

CONSOLATION_QUESTIONS: dict[game.Outcome, str] = {
    game.Outcome.WIN: "負けたいですか？",
    game.Outcome.LOSE: "勝ちたいですか？",
    game.Outcome.DRAW: "あいこなんて面白くないですか？",
}

HAND_PROMPT = "じゃんけんの手を入力してください（1-3、nで終了）: "
INVALID_HAND_MESSAGE = "無効な入力です。1から3の数字を入力してください。"
EXIT_MESSAGE = "ゲームを終了します。"


def ask_yes_no(question: str) -> bool:
    """y/n を聞き、y なら True、n なら False を返す。"""
    while True:
        answer = input(f"{question} (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("無効な入力です。yかnを入力してください。")


def sleep_exit() -> None:
    """「そ れ と も」を1文字ずつ表示する演出。"""
    for character in EXIT_CHARACTERS:
        time.sleep(EXIT_CHARACTER_DELAY_SECONDS)
        print(character)
    time.sleep(EXIT_PAUSE_SECONDS)


def show_consolation(outcome: game.Outcome) -> None:
    """結果に応じて、もう一度遊びたくなるような一言を表示する。"""
    print("あなたは悔しいですか？")
    sleep_exit()
    print(CONSOLATION_QUESTIONS[outcome])
    print("それなら、もう一度挑戦してみましょう。")


def play_round(show_computer_hand: bool) -> game.Outcome | None:
    """1回じゃんけんをして結果を返す。n で終了した場合は None。"""
    computer_hand = game.draw_hand()
    if show_computer_hand:
        print(f"コンピュータの手は: {computer_hand.label}")
    print("只今より、じゃんけんを開始します。")
    print("1: グー, 2: チョキ, 3: パー")

    while True:
        raw = input(HAND_PROMPT)
        if raw.strip().lower() == "n":
            return None

        player_hand = game.parse_hand(raw)
        if player_hand is None:
            print(INVALID_HAND_MESSAGE)
            continue

        outcome = game.judge(player_hand, computer_hand)
        print(OUTCOME_MESSAGES[outcome])
        show_consolation(outcome)
        return outcome


def play_until_wins(
    show_computer_hand: bool, target_wins: int = TARGET_WINS
) -> None:
    """プレイヤーが target_wins 勝するまでじゃんけんを繰り返す。"""
    wins = 0
    while wins < target_wins:
        result = play_round(show_computer_hand)
        if result is None:
            print(EXIT_MESSAGE)
            return
        if result is game.Outcome.WIN:
            wins += 1
        if wins >= target_wins:
            print("おめでとうございます！ゲームクリアです。")
            return
        print(
            f"現在の勝利数: {wins}。あと{target_wins - wins}回勝利でゲームクリアです。"
        )


def play_until_quit(show_computer_hand: bool) -> None:
    """プレイヤーが n を入力するまでじゃんけんを繰り返す。"""
    while True:
        result = play_round(show_computer_hand)
        if result is None:
            print(EXIT_MESSAGE)
            return
        if not ask_yes_no("\nもう一度プレイしますか?"):
            print(EXIT_MESSAGE)
            return


def play_once(show_computer_hand: bool) -> None:
    """1回だけプレイして終了する。"""
    play_round(show_computer_hand)
    print(EXIT_MESSAGE)


def play_first_to_three(show_computer_hand: bool) -> None:
    """プレイヤーかコンピューターが3勝するまで続けるモード。"""
    player_wins = 0
    computer_wins = 0
    round_number = 1
    print(
        "このモードはあなたもしくはコンピューターが3勝するまで終わりません。\n"
        "では、始めましょう。"
    )
    time.sleep(0.4)
    print("準備はよろしいです。")

    while player_wins < TARGET_WINS and computer_wins < TARGET_WINS:
        print(f"Round {round_number}")
        result = play_round(show_computer_hand)
        if result is None:
            print(EXIT_MESSAGE)
            return
        if result is game.Outcome.WIN:
            player_wins += 1
        elif result is game.Outcome.LOSE:
            computer_wins += 1

        if player_wins >= TARGET_WINS or computer_wins >= TARGET_WINS:
            break

        print(
            f"現在の勝利数は、\nコンピューター{computer_wins}勝、\n"
            f"あなた{player_wins}勝です。\nがんばってください!"
        )
        time.sleep(0.18)
        round_number += 1

    if player_wins >= TARGET_WINS:
        print("あなたの勝利ですね")
    else:
        print("あなたは敗北者です。")


def select_mode() -> GameMode:
    """ゲームモードを選ばせる。無効な入力やキャンセル時はやり直す。"""
    while True:
        print(f"\n{MODE_MENU}")
        raw = input("選択肢 (1-4): ").strip()
        try:
            mode = GameMode(int(raw))
        except ValueError:
            print("\n無効な入力です。1から4の数字を入力してください。")
            continue

        if ask_yes_no(
            f"\nOK、あなたの選択は {mode.value} です。これでよろしいですか？"
        ):
            return mode
        print("\n選択をキャンセルしました。もう一度選んでください。")


def select_show_computer_hand() -> bool:
    """コンピューターの手を表示するか選ばせる。"""
    return ask_yes_no("\nコンピューターの手を表示しますか？（全モードに適用されます）")


MODE_HANDLERS: dict[GameMode, Callable[[bool], None]] = {
    GameMode.THREE_WINS: play_until_wins,
    GameMode.REPEAT_UNTIL_QUIT: play_until_quit,
    GameMode.SINGLE_PLAY: play_once,
    GameMode.FIRST_TO_THREE: play_first_to_three,
}


def main() -> None:
    mode = select_mode()
    show_computer_hand = select_show_computer_hand()
    MODE_HANDLERS[mode](show_computer_hand)


if __name__ == "__main__":
    main()
