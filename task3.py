def y (a):
    sum = 0
    le_n = 0
    for i in a:
        le_n = le_n + 1
    count = 0
    for i in a:
        if i == a[le_n - 1]:
            count += 1
    for i in range (0,le_n - 1):    
        if a[i] == " " and a[i+1] != " ":    
            sum += 1
        elif a[i] == a[le_n - 1] and a[le_n - 1] != " ":
            sum += 1
    if count == 1:
        return sum
    else:
        sum = sum - count + 1
        return sum  
text = input("Text: ")
print(y(text))
