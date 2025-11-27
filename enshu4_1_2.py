#enshu4_1.pyの別解
keisan_in = str(input("「2桁の自然数＜四則演算記号＞２桁の自然数」を入力してください。"))

# 許可された演算子かチェック (インデックス2の文字)
operator = keisan_in[2] 

if operator in "+-*/" and len(keisan_in) == 5:
    try:
        # 文字列全体をPythonコードとして実行し、計算結果を得る
        result = eval(keisan_in)
        print(f"{keisan_in}={result}")
    except ZeroDivisionError:
        print("ZeroDivisionError: 0で割ることはできません")
    except Exception:
        # その他の想定外のエラー（例：数字が2桁でない、入力形式が違うなど）
        print("error")
else:
    # 演算子が不正、または文字列の長さが5文字ではない場合
    print("error")