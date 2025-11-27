#１０以上１００以下の整数について以下の様にprintする
#その整数が素数の場合はそのままprint
#その整数が素数でない場合は、全て約数を格納したリストをprint
import math

# 10から100までの整数をループで確認
for i in range(10, 101):
    # 各整数iの約数を格納するリスト
    divisors = []
    
    # iが素数かどうかを判定するフラグ
    is_prime = True
    
    # 2からiの平方根までの整数で割り切れるか調べる
    # 約数が見つかった場合、divisorsリストに追加
    for j in range(2, int(math.sqrt(i)) + 1):
        if i % j == 0:
            is_prime = False
            divisors.append(j)
            
            # iがjで割り切れる場合、i/jも約数になる
            # jとi/jが同じ値でない場合に限り、i/jも追加
            if j * j != i:
                divisors.append(i // j)

    if is_prime:
        # 素数だった場合、その数をそのまま出力
        print(i)
    else:
        # 素数ではなかった場合、見つかった約数を並び替えて出力
        divisors.sort()
        print(divisors)       
