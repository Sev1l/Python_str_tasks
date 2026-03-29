def f(name):
    if len(name) >= 5 and len(name) <= 15:
        sum_big = 0
        sum_small = 0
        sum_sym = 0
        sum_num = 0
    
        for i in name:
            if i >= "A" and i <= "Z":
                sum_big += 1
            elif i <= "z" and i >= "a":
                sum_small += 1
            elif i >= "0" and i <= "9":
                sum_num += 1
            elif i == "." or i == "-" or i == "~" or i == "_" or i == "=" or i == ":":
                sum_sym += 1
            else:
                return "False! There are useless symbol."
        if sum_big == 0:
            return "False! There should be at least 1 big character"
        elif sum_small == 0:
            return "False! There should be at least 1 small character"
        elif sum_num == 0:
            return "False! There should be at least 1 number"
        elif sum_sym == 0:
            return "False! There should be at least 1 special symbol"
        else:
            return "True! Correct name of file"
    else:
        return "False! There should be 5 <= the number of symbol >= 15"

name = input("File's name: ")
print(f(name))
