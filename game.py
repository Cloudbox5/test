import random as joshu
janken = {"グー": 1, "チョキ": 2, "パー": 3}

def janken_game():
    print("只今より、じゃんけんを開始します。")
    print("1: グー, 2: チョキ, 3: パー")
    print("じゃんけんの手を入力してください。")
    try:
        user_input = int(input("あなたの手を選んでください（1-3）: "))
    except (ValueError, TypeError):
        print("無効な入力です。1から3の数字を入力してください。")
        return
    if user_input not in janken.values():
        print("無効な入力です。1から3の数字を入力してください。")
        return
    hand_by_num = {num: name for name, num in janken.items()}
    user_hand = hand_by_num[user_input]

    computer_input = joshu.randint(1, 3)
    computer_hand = hand_by_num[computer_input]

    print(f"あなたの手: {user_hand}")
    print(f"コンピュータの手: {computer_hand}")

    result = (user_input - computer_input) % 3
    if result == 0:
        print("あいこです。")
    elif result == 2:
        print("あなたの勝ちです！")
    else:
        print("あなたの負けです…")


if __name__ == "__main__":
    janken_game()