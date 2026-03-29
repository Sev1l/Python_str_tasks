def f(name):
    if len(name) > 10:
        return False
    else:
        for i in name:
            if i == "/" or i == ":" or i == "*" or i == "?" or i == '"' or i == '<' or i == ">" or i == "|":
                return False
            else:
                continue
        return True
    
                
name = input("File's name: ")
if f(name) == False:
    print(f'Faylin adlandirilmasi yanlisdir!')
else:
    print(f'Faylin adlandirilmasi dogrudur!')

