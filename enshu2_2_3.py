#以下のような仕様の宝くじをランダムに選んで購入した場合1～3等のいずれかに当選するまでに要した金額、
#何枚で何等bに当籤したかをprint
#宝くじの番号は「100000」から番号「19999」までの1枚ずつ計１０万枚
#1等の当選番号は「123456」
#2等は「上5桁が12222」のもの
#3等は「上4桁が1333」のもの
#宝くじは1枚金額300円
import random
kuji_list = list(range(100000,200000))
kuji_list_random =random.sample(kuji_list,len(kuji_list))

for i in range(len(kuji_list_random)):
    if kuji_list_random[i] == 123456:
        num =i+1
        print(f"{300*num}円{num}枚目で１等当選")
        break
    elif str(kuji_list_random[i])[:5] == "12222":
        num =i+1
        print(f"{300*num}円{num}枚目で2等当選")
        break
    elif str(kuji_list_random[i])[:4] == "1333":
        num =i+1
        print(f"{300*num}円{num}枚目で3等当選")
        break
