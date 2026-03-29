def change(text,new_ind):
    new_text = ""
    text = text[::-1]
    count = 0
    for i in text:
         if i == ".":
              count += 1
    if count == 0:
        new_text = new_text + text[::-1] + "."
    else:
        for i in range(0,len(text)):
            if text[i] != ".":
                  continue
            else:
                 new_text += text[i:]
                 break
        new_text = new_text[::-1]
    new_text += new_ind
    return new_text
            
            
text = input("Faylin adi: ")
new_ind = input("Yeni genislenmenin adi: ")
print(f'Netice: {change(text,new_ind)}')
