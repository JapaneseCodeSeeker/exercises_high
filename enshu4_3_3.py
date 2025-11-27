#テーマ：計算機を作る
#「自然数＜四則演算記号＞自然数＜四則演算記号＞自然数」という計算式がinputされた場合にその結果をprint
#ただし「+、-、*、/」以外の演算記号は使わないものとします。
#例：123+4-56，56*6789+1234，90+12/5，12*40000/5
keisan_in = str(input("「自然数＜四則演算記号＞自然数＜四則演算記号＞自然数」を入力してください。"))

# 演算記号の位置を特定
kigou_index_list = []
for i in range(len(keisan_in)):
    if keisan_in[i] in "+-*/":
        kigou_index_list.append(i)

kigou1_index = kigou_index_list[0]
kigou2_index = kigou_index_list[1]

# 各要素を抽出
keisan_symbol1 = keisan_in[kigou1_index]
keisan_symbol2 = keisan_in[kigou2_index]

# **重要**: 計算に使用するため、文字列を整数に変換
keisan_no1 = int(keisan_in[:kigou1_index])
keisan_no2 = int(keisan_in[kigou1_index+1:kigou2_index])
keisan_no3 = int(keisan_in[kigou2_index+1:])

# 最終結果を格納する変数
total = 0

# --- 演算子の優先順位を考慮した計算ロジック ---

# Case 1: 優先順位が高い演算子（*, /）が2番目にある場合 (例: 10+2*3, 10-6/2)
# この場合、先に2番目の演算子で計算してから、1番目の演算子で全体の計算を行う。
if (keisan_symbol1 =="+" or keisan_symbol1=="-") and (keisan_symbol2 =="*" or keisan_symbol2 =="/"):
    
    # 2番目の計算 (keisan_no2 <sym2> keisan_no3) を先に実行
    if keisan_symbol2 =="*":
        total_sub = keisan_no2 * keisan_no3
    else: # keisan_symbol2 == "/"
        total_sub = keisan_no2 / keisan_no3
    
    # 1番目の計算 (keisan_no1 <sym1> total_sub) を実行
    if keisan_symbol1 =="+":
        total = keisan_no1 + total_sub
    else: # keisan_symbol1 == "-"
        total = keisan_no1 - total_sub

# Case 2: 優先順位が低い、または同じ演算子が連続する場合 (例: 10+2+3, 10*2/4, 10*2+3)
# 左から順番に計算を行う (左結合性)。
else:
    # 1番目の計算 (keisan_no1 <sym1> keisan_no2) を先に実行
    total_sub = 0
    if keisan_symbol1 == "+":
        total_sub = keisan_no1 + keisan_no2
    elif keisan_symbol1 == "-":
        total_sub = keisan_no1 - keisan_no2
    elif keisan_symbol1 == "*":
        total_sub = keisan_no1 * keisan_no2
    elif keisan_symbol1 =="/":
        total_sub = keisan_no1 / keisan_no2

    # 2番目の計算 (total_sub <sym2> keisan_no3) を実行
    if keisan_symbol2 =="+":
        total = total_sub + keisan_no3
    elif keisan_symbol2 == "-":
        total = total_sub - keisan_no3
    elif keisan_symbol2 == "*":
        total = total_sub * keisan_no3
    elif keisan_symbol2 == "/":
        total = total_sub / keisan_no3
    
# 結果を出力
print(f"{keisan_no1}{keisan_symbol1}{keisan_no2}{keisan_symbol2}{keisan_no3}={total}")