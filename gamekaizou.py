from game import janken_game
    
def threeroop(a: int = 0) -> None:
    while a < 3:
        result = janken_game()
        if result == 1:
            a += result
        if a == 3:
            print("おめでとうございます！ゲームクリアです。")
            return None
        print(f"現在の勝利数: {a}。あと{3-a}回勝利でゲームクリアです。")

def rooplay() -> None:
    while True:
        threeroop()
        play_again = input("もう一度プレイしますか？ (y/n): ")
        if play_again.lower() != 'y':
            print("ゲームを終了します。")
            break
def play() -> None:
    janken_game()
    print("ゲームを終了します。")
if __name__ == "__main__":
    play()
