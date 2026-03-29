text = input("Text: ")
new = ""
s = 0
for i in text:
    if i != "+" and i != "-":
        new += i
    else:
        s += int(new)
        if i == "-":
            new = "-"
        else:
            new = ""
s += int(new)
print(s)

            
    
