def count_i(output,i):
    count = 0
    for z in output:
        if z == i:
            count += 1
    return count
text = input("Text: ")
output = ""
for i in text:
    if count_i(output,i) == 0:
        if i == "A" or i == "O" or i == "U" or i == "E" or i == "b" or i == "c" or i == "m" or i == "f":
            output = output + "'" + i + "' "
        elif i == "3" or i == "5" or i == "7" or i == "9" or i == "?" or i == "!" or i == "," or i == ";":
            output = output + "'" + i + "' "
        else:
            continue
print(f'{output}simvollari var.')
        
