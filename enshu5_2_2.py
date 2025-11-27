#シーザー暗号解読
#「SPXHTXZPX!DBTSTIDJVDOPXBPHJ!」は、あるローマ字表記の日本語が、右方向にある数だけシフトされたものです。
#”暗号化する前の文字列”と”用いられたシーザー暗号の鍵（＝右に何文字シフトされていたか”を調べて出力して下さい
#ただし！は暗号化されないものとします。出力形式は問いません。
#模範解答

alphabet ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
word="SPXHTXZPX!DBTSTIDJVDOPXBPHJ!"

for shift in range(1,26):
    angou=""
    for i in word:
        if i not in alphabet:
            angou=angou+i
            continue
        index=alphabet.index(i)
        if index+shift <= 25:
            shift_index=index+shift
        else:
            shift_index=index+shift-26 
        angou= angou+alphabet[shift_index]

    print(f"左に{26-shift}文字で複合したもの↓")
    print(angou)
    print("-------------------------------------------")