#テーマ：計算機を作る
#「2桁の自然数＜四則演算記号＞２桁の自然数」という計算式がinputされた場合に計算結果をprintする
#ただし「+,-,*,/」以外の演算子が使用している場合は"error"とprintする。
total=0
keisan_in = str(input("「2桁の自然数＜四則演算記号＞２桁の自然数」を入力してください。"))
keisan_no1 = int(keisan_in[:2])
keisan_symbol = keisan_in[2]
keisan_no2 = int(keisan_in[3:])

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

else:
    print("error")








