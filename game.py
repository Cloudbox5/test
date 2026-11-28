import random as joshu

def janken_game():
    janken = {"グー": 1, "チョキ": 2, "パー": 3}
    computer_hand,computer_value = joshu.choice(list(janken.items()))
    print(f"コンピュータの手は: {computer_hand}")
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
    if user_input == computer_value:
        print("あいこです。")
        return
    if user_input == 1:
        if computer_value == 2:
            print("あなたの勝ちです。")
        else:
            print("あなたの負けです。")
    elif user_input == 2:
        if computer_value == 3:
            print("あなたの勝ちです。")
        else:
            print("あなたの負けです。")
    elif user_input == 3:
        if computer_value == 1:
            print("あなたの勝ちです。")
        else:
            print("あなたの負けです。")
if __name__ == "__main__":
    janken_game()