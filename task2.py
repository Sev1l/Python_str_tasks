text = input("Text: ")
Newtext = ""
for i in text:
    if i == "a":
        Newtext += "b"
    elif i == "A":
        Newtext += "B"
    elif i == "b":
        Newtext += "a"
    elif i == "B":
        Newtext += "A"
    else:
        Newtext += i
print (Newtext)
        
