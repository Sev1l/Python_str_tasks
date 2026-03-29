def find_index(text,word):
    len_text = len(text)
    len_word = len(word)

    for i in range(0,len_text - len_word + 1):
        if text[i:i+len_word] == word:
            return i
    return -1
def replace(text,word,to_what):
    new_text = ""
    count = 0

    while True:
        p = find_index(text,word)
        if p != -1:
            new_text += text[:p] + to_what
            count += 1
            text = text[p+len(word):]
        else:
            new_text += text
            print(f'Word"s count that were changed: {count}')
            return new_text
        
text = input("Text: ")
word = input("What to change?: ")
to_what = input("To what to change?: ")
Text = ""
for i in text:
    if i>="A" and i<="Z":
        Text += chr(ord(i) + 32)
    else:
        Text += i

print(f'New text: {replace(Text,word,to_what)}')
