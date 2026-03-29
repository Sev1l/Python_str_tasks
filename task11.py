def new_text(text):
    count = 1
    new_text = ""
    for i in text:
        if i != " ":
            if count != 2:
                new_text += i
            count += 1
        else:
            new_text += i
            count = 1
    return new_text
    
            
text = input("Text: ")
print(new_text(text))
