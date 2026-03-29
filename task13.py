text = input("Text: ")
new = ""
s = 0
for i in text:
    if i != "+":
        new += i
    else:
        s += int(new)
        new = ""
s += int(new)
print(s)
        
