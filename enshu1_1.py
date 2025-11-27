#10以上１００以下の素数を順番にprintして下さい。
import math
prime_number = []
for i in range(10,101):
    if i % 2 == 0:
        continue

    is_prime = True
     # 3から平方根までの奇数で割り切れるか調べる
    for a in range(3,int(math.sqrt(i))+1,2):
        if i % a == 0:
            is_prime = False
            break
      # 割り切れなかった場合、素数と判定する   
    if is_prime:
        prime_number.append(i)

print(prime_number)
