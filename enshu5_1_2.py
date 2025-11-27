#シーザー暗号の解読
#例えば：”右に5文字シフトのシーザー暗号”だと、「PYTHON」が「UDYMTS」となります。
#大文字アルファベットで書かれた英単語がinputされた際に、”右に５文字シフトのシーザー暗号”の文字をprint

alphabet ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
word=input()

angou=""
for i in word:
    index=alphabet.index(i)
    if index+5 <= 25:
        shift_index=index+5
    else:
        shift_index=index+5-26 
    angou= angou+alphabet[shift_index]

print(angou)