#以下の仕様の宝くじを１まいづつランダムに購入していった場合、何枚目で当選か、当選まで使った金額をprint
#宝くじの番号は「100000」から番号「19999」までの1枚ずつ計１０万枚
#1等の当選番号は「123456」
#宝くじは1枚金額300円

import random

# 仕様
MIN_NUMBER = 100000
MAX_NUMBER = 199999
TICKET_PRICE = 300
WINNING_NUMBER = 123456
TOTAL_TICKETS = MAX_NUMBER - MIN_NUMBER + 1 # 10万枚

pay_money = 0
is_win = False # 当選したかどうかを記録するフラグ

# 1枚ずつランダムに購入し、当選番号が出るまで続ける
for i in range(1, TOTAL_TICKETS + 1):
    # 指定の範囲からランダムに一つの数を抽出
    purchased_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    
    if purchased_number == WINNING_NUMBER:
        # 当選した場合の処理
        pay_money = TICKET_PRICE * i
        is_win = True
        break
if is_win:
    print(f"当選！")
    print(f"当選までの回数は {i} 回です。")
    print(f" 当選までにかかった金額は {pay_money:,} 円です。")
else:
    # 10万回試行しても当選しなかった場合の処理
    # ループが最後まで実行された場合、i は TOTAL_TICKETS の値（100000）
    pay_money = TICKET_PRICE * TOTAL_TICKETS
    print("残念...")
    print(f"10万枚すべて購入しましたが、当選番号は見つかりませんでした。")
    print(f" 使った総額は {pay_money:,} 円です。")