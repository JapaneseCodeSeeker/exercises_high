#以下のような仕様の宝くじをランダムに選んで購入した場合1～3等のいずれかに当選するまでに要した金額、
#何枚で何等bに当籤したかをprint
#宝くじの番号は「100000」から番号「19999」までの1枚ずつ計１０万枚
#1等の当選番号は「123456」
#2等は「上5桁が12222」のもの
#3等は「上4桁が1333」のもの
#宝くじは1枚金額300円
import random

# --- 仕様 ---
MIN_NUMBER = 100000
MAX_NUMBER = 199999
TICKET_PRICE = 300
TOTAL_TICKETS = MAX_NUMBER - MIN_NUMBER + 1 # 100000枚

# 当選条件 (定数として定義)
WINNING_NUMBER_1ST = 123456
WINNING_PREFIX_2ND = "12222" # 上5桁
WINNING_PREFIX_3RD = "1333"  # 上4桁

# --- 変数の初期化 ---
pay_money = 0
win_grade = 0 # 当選等級 (1, 2, 3)
is_win = False
i = 0 # ループ外でも回数を使えるよう初期化

# --- 抽選シミュレーション ---
for i in range(1, TOTAL_TICKETS + 1):
    # 指定の範囲からランダムに一つの数を抽出
    purchased_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    
    # 判定のために数値を文字列に変換 (毎回変換するよりループの外で一度だけ行う方が効率的ですが、
    # 既存のロジックに合わせてループ内で処理します)
    num_str = str(purchased_number)
    
    # 1等判定: 完全一致
    if purchased_number == WINNING_NUMBER_1ST:
        win_grade = 1
        is_win = True
        break
        
    # 2等判定: 上5桁が"12222"
    # ⭐ 修正点: [0:5]で先頭5文字を取得
    if num_str[0:5] == WINNING_PREFIX_2ND:
        win_grade = 2
        is_win = True
        break
        
    # 3等判定: 上4桁が"1333"
    # ⭐ 修正点: [0:4]で先頭4文字を取得
    if num_str[0:4] == WINNING_PREFIX_3RD:
        win_grade = 3
        is_win = True
        break
        
    # continueはあっても動作に影響しませんが、breakでループが終了するため不要です。
    # continue

# --- 結果の出力 ---

if is_win:
    # 当選した場合
    pay_money = TICKET_PRICE * i
    print(f"🎉 {win_grade}等に当選！")
    print(f"➡️ 当選までの回数は {i:,} 枚です。")
    print(f"💰 要した金額は {pay_money:,} 円です。")
else:
    # 当選しなかった場合
    pay_money = TICKET_PRICE * TOTAL_TICKETS
    print("😢 残念...")
    print(f"➡️ 10万枚すべて購入しましたが、1～3等の当選番号は見つかりませんでした。")
    print(f"💰 使った総額は {pay_money:,} 円です。")