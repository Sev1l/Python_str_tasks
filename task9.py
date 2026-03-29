def find_index(text,word):
    len_text = len(text)
    len_word = len(word)
    for i in range(0,len_text - len_word + 1):
        if text[i:i + len_word] == word:
            return i
    return -1
def replace(text,word,to_what):
    new_text = ""

    while True:
        p = find_index(text,word)

        if p != -1:
            new_text += text[:p] + to_what
            text = text[p + len(word):]
        else:
            new_text += text
            return new_text
def count(text,word,to_what):
    count = 0
    while True:
        p = find_index(text,word)

        if p != -1:
            count += 1
            text = text[p + len(word):]
        else:
            return count
    
    
text = input("Text: ")
word = input("What to cahnge: ")
to_what = input("To what to change: ")
print(f'New text: {replace(text,word,to_what)}')
print(f'Words" count that were changed: {count(text,word,to_what)}')
