def y (txt):
    le_n = 0
    for i in txt:
        le_n += 1
    count = 0
    len_word = 0
    word = ""
    long_word = ""
    for i in range(0,le_n):
        if txt[i] != " ":
            count += 1
            word += txt[i]
        elif count >= len_word:
            len_word = count
            long_word = word
            word = ""
            count = 0
        else:
            word = ""
            count = 0
    if count > len_word:
        return word
    else:
        return long_word       
text = input("Text: ")
a = y(text)
count = 0
for i in a: 
    count += 1
print(f' The longest word: {a}, its size: {count}')
5
