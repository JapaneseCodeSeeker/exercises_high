#１０以上１００以下の整数について以下の様にprintする
#その整数が素数の場合はそのままprint
#その整数が素数でない場合は、全て約数を格納したリストをprint

for i in range(10, 101):
    flag = 0
    yakusu_list=[1]
    for j in range(2,i):
        if i % j == 0:
            yakusu_list.append(j)
            flag=1
            
    if flag== 0:
        print(i)
    else:
        yakusu_list.append(i)
        print(yakusu_list)