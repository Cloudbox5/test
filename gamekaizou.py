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
if __name__ == "__main__":
    rooplay()
