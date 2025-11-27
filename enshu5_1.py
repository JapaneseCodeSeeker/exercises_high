#シーザー暗号の解読
#例えば：”右に5文字シフトのシーザー暗号”だと、「PYTHON」が「UDYMTS」となります。
#大文字アルファベットで書かれた英単語がinputされた際に、”右に５文字シフトのシーザー暗号”の文字をprint

import string

# AからZまでの大文字が格納された文字列
alphabet_uppercase = string.ascii_uppercase
alphabet_box = []
caesar_text = []

for a in range(0,3):
    for b in alphabet_uppercase:
        alphabet_box.append(b)

choice_text = input("アルファベットの大文字で英単語を入れて下さい。")

for i in choice_text:
    no = 0
    for w in alphabet_box:
        no += 1
        if i == w:
            caesar_text.append(alphabet_box[no+4])
            break

# 空文字列("")で結合する
caesar_sentence = "".join(caesar_text)

print(f"シーザー暗号化されたものは{caesar_sentence}")
        


