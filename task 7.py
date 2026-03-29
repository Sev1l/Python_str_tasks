def find_index(text,what):
    len_text = len(text)
    len_what = len(what)
    for i in range(0,len_text - len_what +1):
        if text[i:i+len_what] == what:
            return i
    return -1
def replace(text,what,to_what):
    new_text = ""
    while True:
        p = find_index(text,what)

        if p != -1:
            new_text += text[:p] + to_what
            text = text[p + len(what):]
        else:
            new_text += text
            return  new_text     
        
  
                
text = input("Text: ")
what = input("What to change: ")
to_what = input("To what to change: ")
print(replace(text,what,to_what))
