#コラッツ予想
#「任意の正の整数nに対して以下の操作を繰り返した時に、必ず１に到達する」という予想
#nが偶数の場合は、nを２で割る
#nが奇数の場合は、nに３をかけて１足す
#２以上１００以下の整数に対して、コラッツ予想が成り立つかどうか
#各整数について１に到達するまでの回数も調べる

# 2以上100以下の整数に対して調べる
for original_n in range(2, 101):
    #  操作対象の数値を保持する変数 (current_n) を初期化
    current_n = original_n
    
    count = 0
    
    #  コラッツ操作を繰り返すための while ループ
    #    current_n が 1 になるまで繰り返す
    for i in range(10000):
        if current_n == 1:
            break
        
        # 偶数の場合
        if current_n % 2 == 0:
            current_n = current_n // 2  # 整数除算 (コラッツ予想では結果が整数になるため)
        
        # 奇数の場合
        else: # elif current_n % 2 != 0: と同じ意味
            current_n = current_n * 3 + 1
        
        # 操作回数をカウント
        count += 1
        
    # while ループが終了（current_n が 1 になった）後の結果出力
    print(f"整数 {original_n} は {count} 回の操作で 1 に到達しました。")