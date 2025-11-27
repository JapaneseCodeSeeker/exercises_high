#以下の仕様の宝くじを１まいづつランダムに購入していった場合、何枚目で当選か、当選まで使った金額をprint
#宝くじの番号は「100000」から番号「19999」までの1枚ずつ計１０万枚
#1等の当選番号は「123456」
#宝くじは1枚金額300円
import random
kuji_list = list(range(100000,200000))
kuji_list_random =random.sample(kuji_list,len(kuji_list))
num=kuji_list_random.index(123456)+1
print(f"{num}枚目{300*num}円")