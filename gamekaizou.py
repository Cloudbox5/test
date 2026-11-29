import random as joshu
import time as sleep

def sleep_exit() -> None:
            sleep.sleep(1)
            print("そ")
            sleep.sleep(1)
            print("れ")
            sleep.sleep(1)
            print("と")
            sleep.sleep(1)
            print("も")
            sleep.sleep(0.2)
            return None

def exit_game(flag: int = 1) -> None:
        
        if flag == 1:
            print("あなたは悔しいですか？")
            sleep_exit()
            print("負けたいですか？")
            print("それなら、もう一度挑戦してみましょう。")
        if flag == 2:
            print("あなたは悔しいですか？")
            sleep_exit()
            print("勝ちたいですか？")
            print("それなら、もう一度挑戦してみましょう。")
        if flag == 3:
            print("あなたは悔しいですか？")
            sleep_exit()
            print("あいこなんて面白くないですか？")
            print("それなら、もう一度挑戦してみましょう。")

def janken_game() -> None | int:
    global a
    janken: dict[str, int] = {"グー": 1, "チョキ": 2, "パー": 3}
    computer_hand: str
    computer_value: int
    computer_hand, computer_value = joshu.choice(list(janken.items()))
    print(f"コンピュータの手は: {computer_hand}")
    print("只今より、じゃんけんを開始します。")
    print("1: グー, 2: チョキ, 3: パー")
    print("じゃんけんの手を入力してください。")
    flag_game: int = 0
    try:
        user_input: int = int(input("あなたの手を選んでください（1-3）: "))
    except (ValueError, TypeError):
        print("無効な入力です。1から3の数字を入力してください。")
        return 
    if user_input not in janken.values():
        print("無効な入力です。1から3の数字を入力してください。")
        return
    if user_input == computer_value:
        print("あいこです。")
        flag_game = 3
    elif user_input == 1:
        if computer_value == 2:
            print("あなたの勝ちです。")
            flag_game = 1
        else:
            print("あなたの負けです。")
            flag_game = 2
    elif user_input == 2:
        if computer_value == 3:
            print("あなたの勝ちです。")
            flag_game = 1
        else:
            print("あなたの負けです。")
            flag_game = 2
    elif user_input == 3:
        if computer_value == 1:
            print("あなたの勝ちです。")
            flag_game = 1
        else:
            print("あなたの負けです。")
            flag_game = 2
    exit_game(flag_game)
    if flag_game == 1:
         return 1
def rooplay(a: int) -> None:
     while a < 3:
          result = janken_game()
          if result == 1:
               a += result
          if a == 3:
               print("おめでとうございます！ゲームクリアです。")
               return None
          print(f"現在の勝利数: {a}。あと{3-a}回勝利でゲームクリアです。")
a: int = 0
if __name__ == "__main__":
    rooplay(a)
