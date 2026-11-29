from game import janken_game

def threeroop(a: int = 0) -> None: #通算勝利数が3になるまでじゃんけんを繰り返すモード。
    while a < 3:
        result = janken_game()
        if result == 9:
            print("ゲームを終了します。")
            break
        elif result == 1:
            a += result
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
        play_again = input("もう一度プレイしますか？ (y/n): ")
        if play_again.lower() != 'y':
            print("ゲームを終了します。")
            break
def play() -> None: #終了表示付き。ぶっちゃけいらないと思うが、なんとなくで残している。
    janken_game()
    print("ゲームを終了します。")
def select_mode() -> int: #無効な入力やキャンセル時は選択をやり直す。
    while True:
        try:
            choice: int = int(input("じゃんけんモードを選択してください:\n1: 勝利数3回で終了\n2: Nを入力するまで繰り返す\n3: 1回だけプレイ\n選択肢 (1-3): "))
        except ValueError:
            print("無効な入力です。1から3の数字を入力してください。")
            continue
        if choice not in (1, 2, 3):
            print("無効な選択です。1から3の数字を入力してください。")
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
