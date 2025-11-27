#シーザー暗号解読
#「SPXHTXZPX!DBTSTIDJVDOPXBPHJ!」は、あるローマ字表記の日本語が、右方向にある数だけシフトされたものです。
#”暗号化する前の文字列”と”用いられたシーザー暗号の鍵（＝右に何文字シフトされていたか”を調べて出力して下さい
#ただし！は暗号化されないものとします。出力形式は問いません。

#プログラムを組み前に、自分なりの仮説として暗号の"X"と"D"がローマ字の母音と仮定する。

#自分で途中まで考えましたが、ギブアップしました。エラーが残っていると思うので、実行しないで下さい。

alphabet ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
angou="SPXHTXZPX!DBTSTIDJVDOPXBPHJ!"
index_x_box = []
index_d_box = []
anser_text = []


for i in angou:
    if i == "X":
        index_x_i=alphabet.index(i)
        for a in alphabet:
            if a == "a":
                index_x_box.append(alphabet.index(a))
            elif a == "i":
                index_x_box.append(alphabet.index(a))
            elif a == "u":
                index_x_box.append(alphabet.index(a))
            elif a == "e":
                index_x_box.append(alphabet.index(a))

    if i =="D":
        index_d_i=alphabet.index(i)
        for a in alphabet:
            if a == "a":
                index_d_box.append(alphabet.index(a))
            elif a == "i":
                index_d_box.append(alphabet.index(a))
            elif a == "u":
                index_d_box.append(alphabet.index(a))
            elif a == "e":
                index_d_box.append(alphabet.index(a))

for x in index_x_box:
    for d in index_d_box:
        if x == d:
            if x >= index_x_i:
                no = x - index_x_i
            else:
                no = x + 26 - index_x_i

for an in angou:
    for al in alphabet:
        if an == al:
            no2= al +no
            if no2 >=26:
                anser_text.append(no2)
            else:
                no3=no2-26
                anser_text.append(no3)

anser_sentence = "".join(anser_text)





