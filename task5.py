def soyad(x):
    soy_ad = ""
    for i in x:
        if i != " ":
            soy_ad += i
        else:
            return soy_ad
def inisial(y):
    count = 0
    for i in y:
        count += 1
    inis = ""
    for i in range(0,count):
        if y[i] == " ":
            inis += y[i+1]
            len_inis = 0
            for z in inis:
                len_inis += 1
                if len_inis < 2:
                    continue
                else:
                    new_inis = " "
                    for i in inis:
                        new_inis = new_inis + i + "."
                    return new_inis
                
    
                
text = input("Soyad, ad ve ata adinizi daxil edin:(Sozler arasinda bosluq olmalidir) ")
print(f'Netice: {inisial(text)}{soyad(text)}')
