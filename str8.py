def find_index(text,word):
    len_text = len(text)
    len_word = len(word)
    for i in range(0,len_text - len_word + 1):
        if text[i:len_word+i] == word:
            return i
    return -1
def count(text,word):
    count = 0
    while True:
        p = find_index(text,word)

        if p != -1:
            count += 1
            text = text[p + len(word):]
        else:
            return count
        
        
text = input("Text: ")
word = input("Which word do you search?: ")
print(count(text,word))
