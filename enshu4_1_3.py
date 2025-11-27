#enshu4_1.pyの別解
import operator # 組み込みの演算子関数を使うため

keisan_in = str(input("「2桁の自然数＜四則演算記号＞２桁の自然数」を入力してください。"))

# スライスを修正
keisan_no1 = int(keisan_in[:2])
keisan_symbol = keisan_in[2]
keisan_no2 = int(keisan_in[3:])

# 演算子（キー）と対応する処理（値）の辞書を作成
operators = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv, # 標準の割り算
}

# 辞書にキーが存在するかで演算子を判定
if keisan_symbol in operators:
    try:
        # 辞書から対応する関数を取得し、計算を実行
        func = operators[keisan_symbol]
        total = func(keisan_no1, keisan_no2)
        print(f"{keisan_no1}{keisan_symbol}{keisan_no2}={total}")
    except ZeroDivisionError:
        print("ZeroDivisionError: 0で割ることはできません")
else:
    print("error")