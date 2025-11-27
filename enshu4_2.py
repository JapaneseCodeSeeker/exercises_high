#「自然数＜四則演算記号＞自然数」という計算式inputさせた場合の計算結果をprintとして下さい
#自然数は何桁いれるかは自由です
#ただし[+,-,*,/」以外の不正な演算子はつかわれないとする
keisan_in = str(input("「2桁の自然数＜四則演算記号＞２桁の自然数」を入力してください。"))

for i in range(len(keisan_in)):
    if keisan_in[i] in "+-*/":
        kigou_index = i


keisan_no1 = int(keisan_in[:kigou_index])
keisan_symbol = keisan_in[kigou_index]
keisan_no2 = int(keisan_in[kigou_index+1:])

if keisan_symbol in "+-*/":
    if keisan_symbol == "+":
        total = keisan_no1 + keisan_no2
    elif keisan_symbol == "-":
        total = keisan_no1 - keisan_no2
    elif keisan_symbol == "*":
        total = keisan_no1 * keisan_no2
    elif keisan_symbol =="/":
        total = keisan_no1 / keisan_no2

    # 計算成功時のみ結果を出力
    print(f"{keisan_no1}{keisan_symbol}{keisan_no2}={total}")
