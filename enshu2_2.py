#以下のような仕様の宝くじをランダムに選んで購入した場合1～3等のいずれかに当選するまでに要した金額、
#何枚で何等bに当籤したかをprint
#宝くじの番号は「100000」から番号「19999」までの1枚ずつ計１０万枚
#1等の当選番号は「123456」
#2等は「上5桁が12222」のもの
#3等は「上4桁が1333」のもの
#宝くじは1枚金額300円

import random
pay_money = 0
win_number = 0

#当選条件


is_win = False
for i in range(1,100001):
    random_int =random.randint(100000,199999)
    if random_int == 123456:
        win_number = 1
        is_win = True
        break
    if str(random_int)[0:5] == "12222":
        win_number = 2
        is_win = True
        break
    if str(random_int)[0:4] == "1333":
        win_number = 3
        is_win = True
        break

    continue

pay_money = 300 * i

print(f"{win_number}等に当選までの回数は{i}要した金額は{pay_money}です。")
