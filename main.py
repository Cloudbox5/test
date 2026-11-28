from game import janken_game

while True:
    janken_game()
    play_again = input("もう一度プレイしますか？ (y/n): ")
    if play_again.lower() != 'y':
        print("ゲームを終了します。")
        break