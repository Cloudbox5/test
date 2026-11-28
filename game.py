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
    if user_input == 1: