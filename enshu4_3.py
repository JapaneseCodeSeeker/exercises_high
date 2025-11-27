#テーマ：計算機を作る
#「自然数＜四則演算記号＞自然数＜四則演算記号＞自然数」という計算式がinputされた場合にその結果をprint
#ただし「+、-、*、/」以外の演算記号は使わないものとします。
#例：123+4-56，56*6789+1234，90+12/5，12*40000/5
keisan_in = str(input("「2桁の自然数＜四則演算記号＞２桁の自然数」を入力してください。"))

kigou_index_list = []
for i in range(len(keisan_in)):
    if keisan_in[i] in "+-*/":
        kigou_index_list.append(i)

kigou1_index = kigou_index_list[0]
kigou2_index = kigou_index_list[1]

keisan_symbol1 = keisan_in[kigou1_index]
keisan_symbol2 = keisan_in[kigou2_index]

keisan_no1 = keisan_in[:kigou1_index]
keisan_no2 = keisan_in[kigou1_index+1:kigou2_index]
keisan_no3 = keisan_in[kigou2_index+1:]



if keisan_symbol1 in "+-*/" and  keisan_symbol2 in "+-*/":
    if keisan_symbol1 == "*":
        if keisan_symbol2 == "*":
            total = keisan_no1 * keisan_no2 * keisan_no3
        elif keisan_symbol2 == "/":
            total = keisan_no1 * keisan_no2 / keisan_no3
        elif keisan_symbol2 == "+":
            total =keisan_no1 * keisan_no2 + keisan_no3
        elif keisan_symbol2 == "-":
            total =keisan_no1 * keisan_no2 - keisan_no3
    elif keisan_symbol1 == "/":
        if keisan_symbol2 == "*":
            total = keisan_no1 / keisan_no2 * keisan_no3
        elif keisan_symbol2 == "/":
            total = keisan_no1 / keisan_no2 / keisan_no3
        elif keisan_symbol2 == "+":
            total =keisan_no1 / keisan_no2 + keisan_no3
        elif keisan_symbol2 == "-":
            total =keisan_no1 / keisan_no2 - keisan_no3
    elif keisan_symbol1 == "+":
        if keisan_symbol2 == "+":
            total =keisan_no1 + keisan_no2 + keisan_no3
        elif keisan_symbol2 == "-":
            total =keisan_no1 + keisan_no2 - keisan_no3
        elif keisan_symbol2 =="*":
            total = keisan_no2 * keisan_no3 + keisan_no1
        elif keisan_symbol2 == "/":
            total = keisan_no2 / keisan_no3 +keisan_no1
    elif keisan_symbol1 == "-":
        if keisan_symbol2 == "+":
            total =keisan_no1 - keisan_no2 + keisan_no3
        elif keisan_symbol2 == "-":
            total =keisan_no1 - keisan_no2 - keisan_no3
        elif keisan_symbol2 == "*":
            total_sub = keisan_no2 * keisan_no3
            total = keisan_no1 - total_sub
        elif keisan_symbol2 == "/":
            total_sub = keisan_no2 / keisan_no3
            total = keisan_no1 - total_sub
    # 計算成功時のみ結果を出力
    print(f"{keisan_no1}{keisan_symbol1}{keisan_no2}{keisan_symbol2}{keisan_no3}={total}")

