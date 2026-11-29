from game import janken_game
from time import sleep
def threeroop() -> None: #通算勝利数が3になるまでじゃんけんを繰り返すモード。
    a = 0
    while a < 3:
        result = janken_game()
        if result == 9:
            print("ゲームを終了します。")
            break
        elif result == 1:
            a += 1
        if a == 3:
            print("おめでとうございます！ゲームクリアです。")
            return None
        print(f"現在の勝利数: {a}。あと{3-a}回勝利でゲームクリアです。")


def rooplay() -> None: #Nを入力するまでじゃんけんを繰り返す。
    while True:
        sauser = janken_game()
        if sauser == 9:
            print("ゲームを終了します。")
            break
        if sauser is None:
            continue
        print("もう一度プレイしますか?")
        if input("y/n : ").lower() != "y":
            print("ゲームを終了します。")
            break


def play() -> None: #終了表示付き。ぶっちゃけいらないと思うが、なんとなくで残している。
    janken_game()
    print("ゲームを終了します。")


def comthreep() -> None: #コンピュータかプレイヤーが3勝するまで終わらないモード。
    player_wins: int = 0
    computer_wins: int = 0
    aiko: int = 0
    print("このモードはあなたもしくはコンピューターが3勝するまで終わりません。\nでは、始めましょう。")
    sleep(0.4)
    print("準備はよろしいです。")
    print("Round1")
    while player_wins < 3 and computer_wins < 3:
        result = janken_game()
        if result == 9:
            print("ゲームを終了します。")
            return None
        if result == 1:
            player_wins += 1
        elif result == 8:
            computer_wins += 1
        elif result == 7:
            aiko += 1
        elif result is None:
            aiko += 1
        else:
            pass
        if player_wins < 3 and computer_wins < 3:
            print(f"現在の勝利数は、\nコンピューター{computer_wins}勝、\nあなた{player_wins}勝です。\nがんばってください!\nRound{player_wins+computer_wins+aiko+1}")
        sleep(0.18)
    if player_wins == 3:
        print("あなたの勝利ですね")
    if computer_wins == 3:
        print("あなたは敗北者です。")


def select_mode() -> int: #無効な入力やキャンセル時は選択をやり直す。
    while True:
        try:
            choice: int = int(input("じゃんけんモードを選択してください:\n1: 勝利数3回で終了\n2: Nを入力するまで繰り返す\n3: 1回だけプレイ\n4: コンピュータかプレイヤーが3勝するまで繰り返す\n選択肢 (1-4): "))
        except ValueError:
            print("無効な入力です。1から4の数字を入力してください。")
            continue
        if choice not in (1, 2, 3,4):
            print("無効な選択です。1から4の数字を入力してください。")
            continue
        print(f"OK、あなたの選択は {choice} です。これでよろしいですか？")
        if input("y/n : ").lower() != "y":
            print("選択をキャンセルしました。もう一度選んでください。")
            continue
        return choice

if __name__ == "__main__":
    choice = select_mode()
    if choice == 1:
        threeroop()
    elif choice == 2:
        rooplay()
    elif choice == 3:
        play()
    elif choice == 4:
        comthreep()
