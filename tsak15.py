def new_text(text):
    new_text = ""
    for i in text:
        if i != " ":
            new_text += i
        else:
            break
    return new_text
text = input("Text: ")
print(f'First word: {new_text(text)}')
