#以下の仕様の宝くじを１まいづつランダムに購入していった場合、何枚目で当選か、当選まで使った金額をprint
#宝くじの番号は「100000」から番号「19999」までの1枚ずつ計１０万枚
#1等の当選番号は「123456」
#宝くじは1枚金額300円

import random
pay_money = 0

is_win = False
for i in range(1,100001):
    random_int =random.randint(100000,199999)
    if random_int == 123456:
        pay_money = 300 * i
        is_win = True
        break

print(f"当選までの回数は{i}要した金額は{pay_money}です。")
    