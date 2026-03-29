file = input("Faylin unvanini daxil edin: ")
new = ""
for i in file:
    if i != "/":
        new += i
    else:
        print(new)
        new = ""
print(new)
    
            
